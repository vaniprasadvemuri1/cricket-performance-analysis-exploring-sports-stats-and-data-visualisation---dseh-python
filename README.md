# IPL Batting Performance Analysis (DSEH Python)

This is my coursework project for analysing IPL batting performance using Python. I used ball-by-ball match data from [Cricsheet](https://cricsheet.org/), specifically the [IPL JSON dataset](https://cricsheet.org/downloads/ipl_json.zip).

The project converts the raw JSON match files into CSV datasets and uses them for analysis in five Jupyter notebooks. I also created a small Streamlit dashboard to display some of the results.

The analysis focuses only on batting performance, including runs scored, strike rates, and scoring patterns across different phases of an innings. Bowling statistics are not included.

## Project Overview

The main aim of this project was to understand how IPL batting performance changes across players and seasons. I wanted to explore questions such as which players score the most runs, who hits the most sixes, how strike rates differ, and how scoring patterns change between the powerplay, middle overs, and death overs.

I also looked at the relationship between runs scored and strike rate using Pearson and Spearman correlation tests to understand whether there is a statistical relationship between the two.

## How the Project Works

The project is divided into five Jupyter notebooks, with each notebook focusing on a different stage of the analysis.

**01 – Data Extraction**

The first notebook downloads the Cricsheet IPL JSON dataset if it is not already available in `data/raw/`. It then processes the match files and extracts batting information.

The extracted data is organised into two datasets:

- `IPL_Batting_Statistics.csv` – player and season-level batting statistics.
- `IPL_Batting_Innings.csv` – innings-level batting information.

**02 – Data Cleaning**

The second notebook handles data cleaning and preparation. This includes removing duplicate records, correcting data types, and handling batting averages safely. The cleaned datasets are saved as separate CSV files with `_Cleaned` added to their filenames.

**03 – Exploratory Data Analysis (EDA)**

In this notebook, I explore the cleaned batting data using different summaries and visualisations. This includes top run scorers, players with the most sixes, season-wise performance, and strike-rate comparisons.

For strike-rate rankings, I only include players who have faced at least **100 balls in a season**, so that players with very few deliveries do not dominate the results.

**04 – Correlation Analysis**

This notebook examines the relationship between runs scored and strike rate. I use both Pearson and Spearman correlation methods and create a correlation heatmap to visualise the results.

The generated figures are saved in `outputs/figures/`.

**05 – Visualisation**

The final notebook contains additional charts created using Matplotlib and Seaborn for the project report. These include player comparisons, season-wise trends, phase-wise scoring, and batting-position analysis.

The figures are also exported as PNG files at 300 DPI. I have included an interactive player selector using ipywidgets so that individual player statistics can be explored directly in the notebook.

## Streamlit Dashboard

Along with the notebooks, I created a separate Streamlit dashboard (`ipl_dashboard.py`).

The dashboard reads the cleaned batting statistics CSV and displays the data using interactive Plotly charts. It is a separate part of the project, so the visualisations in the Streamlit app are implemented independently rather than reusing the plotting code from the notebooks.

To start the dashboard, run:

```bash
streamlit run ipl_dashboard.py
```

## Note About Seasons

The season labels are taken directly from the Cricsheet JSON files. Some labels may not correspond exactly to the calendar year of the tournament. For example, the label `2007` is often associated with matches played in calendar year 2008, while `2009` may include more than one edition.

I have kept the original season labels from the source data to maintain consistency throughout the extraction and analysis notebooks.

## Project Structure

```text
data/
    raw/                  → Original IPL JSON zip file
    processed/            → Extracted and cleaned CSV files

notebooks/
    01_Data_Collection.ipynb
    02_Data_Preprocessing.ipynb
    03_Exploratory_Data_Analysis.ipynb
    04_Statistical_Analysis.ipynb
    05_Data_Visualization.ipynb

outputs/
    figures/               → Generated charts and visualisations

src/                      → Reusable Python helpers used by notebooks 02–05
    data_io.py            → Load and save batting CSV files
    cleaning.py              → Cleaning logic (notebook 02)
    stats.py                → Correlation helpers (notebooks 04–05)

assets/                   → Images used by the Streamlit dashboard
.streamlit/               → Streamlit theme and app configuration
.vscode/                  → Optional VS Code tasks (e.g. run dashboard)

ipl_dashboard.py          → Streamlit dashboard
requirements.txt          → Required Python libraries
.gitignore                → Files excluded from version control
README.md                 → Project documentation
```

## Libraries Used

The project uses Python 3 and the following libraries:

- **pandas and numpy** – data processing and numerical operations.
- **scipy** – statistical analysis and correlation tests.
- **matplotlib and seaborn** – data visualisation.
- **requests and zipfile** – downloading and extracting the dataset.
- **Jupyter, ipykernel and ipywidgets** – notebook development and interactive features.
- **Streamlit and Plotly** – dashboard development and interactive charts.

The complete list of dependencies is available in `requirements.txt`.

## Setup and Installation

First, create and activate a virtual environment from the project root:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Register the environment as a Jupyter kernel:

```bash
python -m ipykernel install --user --name=ipl-venv --display-name="Python (ipl-venv)"
```

Open Jupyter (Notebook or Lab) from the project root, then run the notebooks in order **01 → 05**. Notebook 01 writes CSV files into `data/processed/`; notebooks 02–05 read those files via the helpers in `src/`. If a notebook reports that `src` cannot be imported, restart the kernel and run the first code cell again (it adds the project root to `sys.path` when the working directory is `notebooks/`).

Main processed outputs include:

- `data/processed/IPL_Batting_Statistics.csv` and `IPL_Batting_Innings.csv` (from notebook 01)
- `data/processed/IPL_Batting_Statistics_Cleaned.csv` and related `_Cleaned` files (from notebook 02)
- Charts saved under `outputs/figures/` (notebooks 03–05; correlation heatmap from notebook 04)

The Streamlit app uses **`IPL_Batting_Statistics_Cleaned.csv`** only. Run it after notebook 02 (or once that file exists):

```bash
streamlit run ipl_dashboard.py
```