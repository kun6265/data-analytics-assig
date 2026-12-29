# Assignment 1: Load and Explore a Dataset

- **Track:** Data Analytics
- **Senior Mentor:** Arjun Mehta
- **Objective:** Import raw CSV data, inspect rows/columns/data types, compute fundamental descriptive summary statistics (mean, median, min, max) using **Python (Pandas)** and **Advanced SQL (CTEs & Window Functions)**, and document 3 initial observations on dataset structure and quality.

---

## Checklist (4/4 Steps Completed)

- [x] **Step 1:** Load a sample CSV dataset (`data/sales_records.csv` — 505 rows × 13 columns)
- [x] **Step 2:** Inspect total rows, column names, data types, missing values, and duplicates
- [x] **Step 3:** Calculate descriptive summary statistics (`mean`, `median`, `min`, `max`, `std`, `Q1`, `Q3`) using **both Pandas and Advanced SQL** (0 mismatches)
- [x] **Step 4:** Document 3 initial observations regarding structure and quality ([OBSERVATIONS.md](OBSERVATIONS.md))

---

## Project Structure

```text
.
├── data/
│   └── sales_records.csv              # Sample sales dataset (505 rows, 13 columns)
├── notebooks/
│   └── assignment1_exploration.ipynb  # Executed Jupyter Notebook (ready to view/run)
├── outputs/
│   ├── category_revenue.csv           # SQL category revenue breakdown
│   ├── duplicate_orders.csv           # Detected exact duplicate orders
│   ├── exploration_summary.json       # Full machine-readable exploration summary
│   ├── schema_inspection.csv          # Column names, dtypes, nulls, unique counts
│   ├── summary_report.md              # Auto-generated Markdown report
│   └── summary_stats.csv              # Descriptive statistics table
├── sql/
│   └── exploration_queries.sql        # Advanced SQL queries (CTE + Window Functions)
├── src/
│   ├── build_notebook.py              # Rebuilds the executed Jupyter Notebook
│   ├── explore_dataset.py             # Main Python/Pandas + SQLite verification script
│   └── generate_dataset.py            # Reproducible CSV dataset generator
├── OBSERVATIONS.md                    # 3 detailed initial observations & next steps
├── requirements.txt                   # Python dependencies
└── README.md                          # Assignment overview & submission guide
```

---

## Key Results Summary

### Dataset Inspection
- **Shape:** 505 rows × 13 columns (500 distinct orders + 5 exact duplicate rows)
- **Missing Values:** `rating` (78 nulls / 15.45%), `discount_pct` (42 nulls / 8.32%)
- **Formatting Issues:** `region` has 23 lowercase rows (8 raw values instead of 4)
- **Bulk Outliers:** 12 orders exceed the IQR upper fence for `quantity`
- **Pandas vs. Advanced SQL Cross-Check:** **0 mismatches**

### Descriptive Summary Statistics (Numeric Columns)

| Column | Non-Null Count | Mean | Median | Min | Max | Std Dev |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `quantity` | 505 | 4.00 | 4.00 | 1.00 | 23.00 | 2.87 |
| `unit_price` | 505 | 1789.74 | 864.11 | 189.21 | 9160.73 | 2317.40 |
| `discount_pct` | 463 | 9.81 | 10.00 | 0.00 | 20.00 | 7.13 |
| `revenue` | 505 | 6394.03 | 2990.48 | 160.19 | 54818.10 | 9578.78 |
| `rating` | 427 | 4.08 | 4.10 | 1.80 | 5.00 | 0.65 |

### 3 Initial Observations (Brief)
1. **Missing values are isolated to optional fields:** Only `rating` (15.45%) and `discount_pct` (8.32%) have nulls; all core transaction fields are 100% complete.
2. **Duplicates and inconsistent casing need cleaning:** 5 exact duplicate orders exist (`ORD-1013`, `ORD-1048`, `ORD-1139`, `ORD-1291`, `ORD-1412`), and 23 `region` values use lowercase casing.
3. **Revenue and unit price are strongly right-skewed:** Mean revenue (6,394.03) is 2.14× the median (2,990.48), driven by high-ticket Furniture orders and 12 bulk-quantity outliers.

See [OBSERVATIONS.md](OBSERVATIONS.md) for full details and recommended cleaning actions.

---

## How to Run Locally

```bash
pip install -r requirements.txt

# Run full Pandas + Advanced SQL exploration and regenerate outputs/
python src/explore_dataset.py

# (Optional) Regenerate sample dataset or Jupyter notebook
python src/generate_dataset.py
python src/build_notebook.py
```

You can also open `notebooks/assignment1_exploration.ipynb` directly in Jupyter Lab / VS Code to inspect every step and pre-executed output.
