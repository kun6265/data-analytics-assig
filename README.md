# Data Analytics Assignments

Repository containing completed deliverables for **Assignment 1** (Load & Explore), **Assignment 2** (Data Cleaning & Exploratory Visualization), and **Assignment 3** (1-Page Data Analysis Report) using **Python (Pandas, Matplotlib, Seaborn)**, **Jupyter Notebook**, **SQLite Advanced SQL**, and **Google BigQuery Standard SQL**.

---

## Assignment 3: Create a Simple Data Analysis Report

### Checklist (4/4 Steps Completed)
- [x] **Step 1:** Structured a **1-page summary report** with **Background**, **Key Findings**, and **Conclusion** sections
- [x] **Step 2:** Embedded the **2 best visual charts** (Category/Region Bar Chart & Monthly Revenue Line Chart) with explanatory bullet points
- [x] **Step 3:** Highlighted the **top 3 actionable business takeaways** backed by FY 2026 metrics
- [x] **Step 4:** Formatted neatly with executive headings, KPI cards, clear typography, and exact single-page A4 layout

### Deliverables
- **1-Page Stakeholder PDF Report:** [outputs/data_analysis_report_1page.pdf](outputs/data_analysis_report_1page.pdf)
- **Preview Image:** ![1-Page Data Analysis Report](outputs/data_analysis_report_1page.png)
- **GitHub Markdown Report:** [DATA_ANALYSIS_REPORT.md](DATA_ANALYSIS_REPORT.md)
- **BigQuery Synthesis Queries:** [sql/bigquery_summary_queries.sql](sql/bigquery_summary_queries.sql)
- **Report Generator Script:** [src/build_report.py](src/build_report.py)

---

## Assignment 2: Data Cleaning & Exploratory Visualization

### Checklist (4/4 Steps Completed)
- [x] **Step 1:** Identified & handled missing values (`discount_pct`: 42 nulls → `0.0`, `rating`: 78 nulls → median `4.1` with provenance flags), removed **5 exact duplicates**, and standardized **23 lowercase `region` values** → saved clean dataset to [data/sales_records_cleaned.csv](data/sales_records_cleaned.csv) (500 rows, 0 nulls, 0 duplicates).
- [x] **Step 2:** Created **3 well-formatted exploratory charts** in `outputs/charts/`:
  1. Grouped Bar Chart — `01_revenue_by_category_region.png`
  2. Line Chart with 3-Month Moving Average — `02_monthly_revenue_trend.png`
  3. Histogram + KDE Distribution — `03_revenue_distribution.png`
- [x] **Step 3:** Every chart includes clear titles, labeled X/Y axes, value/peak annotations, and visible legends.
- [x] **Step 4:** Concise **2–3 sentence trend summary** for every chart documented in [CHART_SUMMARIES.md](CHART_SUMMARIES.md).

### Key Charts
| Chart | Preview |
| --- | --- |
| **1. Revenue by Category & Region** | ![Category & Region Bar Chart](outputs/charts/01_revenue_by_category_region.png) |
| **2. Monthly Revenue Trend (2026)** | ![Monthly Revenue Line Chart](outputs/charts/02_monthly_revenue_trend.png) |
| **3. Order Revenue Distribution** | ![Revenue Distribution Histogram](outputs/charts/03_revenue_distribution.png) |

See [outputs/cleaning_report.md](outputs/cleaning_report.md) for the full before-vs-after cleaning audit log and [CHART_SUMMARIES.md](CHART_SUMMARIES.md) for the trend summaries.

---

## Assignment 1: Load and Explore a Dataset

### Checklist (4/4 Steps Completed)
- [x] **Step 1:** Loaded sample CSV dataset (`data/sales_records.csv` — 505 rows × 13 columns)
- [x] **Step 2:** Inspected total rows, column names, data types, missing values, and duplicates
- [x] **Step 3:** Computed descriptive summary statistics (`mean`, `median`, `min`, `max`, `std`, `Q1`, `Q3`) using **both Pandas and Advanced SQL** (0 mismatches)
- [x] **Step 4:** Documented 3 initial observations regarding structure and quality ([OBSERVATIONS.md](OBSERVATIONS.md))

---

## Project Structure

```text
.
├── data/
│   ├── sales_records.csv              # Raw sample sales dataset (505 rows, 13 columns)
│   └── sales_records_cleaned.csv      # Cleaned dataset (500 rows, 0 nulls, 0 duplicates)
├── notebooks/
│   └── assignment1_exploration.ipynb  # Executed Jupyter Notebook (Assignment 1)
├── outputs/
│   ├── charts/
│   │   ├── 01_revenue_by_category_region.png
│   │   ├── 02_monthly_revenue_trend.png
│   │   └── 03_revenue_distribution.png
│   ├── category_revenue.csv           # SQL category revenue breakdown
│   ├── cleaning_report.md             # Before vs. after data cleaning audit log
│   ├── cleaning_summary.json          # Machine-readable cleaning & chart metrics
│   ├── duplicate_orders.csv           # Detected exact duplicate orders
│   ├── exploration_summary.json       # Assignment 1 exploration summary
│   ├── schema_inspection.csv          # Column names, dtypes, nulls, unique counts
│   ├── summary_report.md              # Auto-generated Assignment 1 report
│   └── summary_stats.csv              # Descriptive statistics table
├── sql/
│   └── exploration_queries.sql        # Advanced SQL queries (CTE + Window Functions)
├── src/
│   ├── build_notebook.py              # Rebuilds the Assignment 1 Jupyter Notebook
│   ├── clean_and_visualize.py         # Assignment 2 cleaning + 3 charts pipeline
│   ├── explore_dataset.py             # Assignment 1 Pandas + SQLite verification
│   └── generate_dataset.py            # Reproducible CSV dataset generator
├── CHART_SUMMARIES.md                 # 2–3 sentence trend summary for each chart
├── OBSERVATIONS.md                    # Assignment 1: 3 initial observations
├── requirements.txt                   # Python dependencies
└── README.md                          # Project overview & documentation
```

---

## How to Run Locally

```bash
pip install -r requirements.txt

# Assignment 1: Load, inspect & compute Pandas + Advanced SQL stats
python src/explore_dataset.py

# Assignment 2: Clean dataset & generate all 3 exploratory charts
python src/clean_and_visualize.py
```
