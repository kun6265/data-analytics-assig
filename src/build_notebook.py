"""Build `notebooks/assignment1_exploration.ipynb` with verified outputs."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import sqlite3

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "sales_records.csv"
SQL_PATH = ROOT / "sql" / "exploration_queries.sql"
NB_PATH = ROOT / "notebooks" / "assignment1_exploration.ipynb"


def md_cell(text: str) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in text.splitlines()],
    }


def code_cell(code: str, stdout: str, exec_count: int) -> dict:
    return {
        "cell_type": "code",
        "execution_count": exec_count,
        "metadata": {},
        "outputs": [
            {
                "name": "stdout",
                "output_type": "stream",
                "text": [line + "\n" for line in stdout.splitlines()],
            }
        ]
        if stdout
        else [],
        "source": [line + "\n" for line in code.splitlines()],
    }


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    head_out = df.head(5).to_string()

    schema_df = pd.DataFrame(
        {
            "column_name": df.columns,
            "dtype": [str(df[c].dtype) for c in df.columns],
            "non_null_count": [int(df[c].notna().sum()) for c in df.columns],
            "null_count": [int(df[c].isna().sum()) for c in df.columns],
            "null_pct": [round(float(df[c].isna().mean() * 100), 2) for c in df.columns],
            "unique_count": [int(df[c].nunique(dropna=True)) for c in df.columns],
        }
    )
    inspect_out = (
        f"Total rows: {df.shape[0]}\n"
        f"Total columns: {df.shape[1]}\n"
        f"Duplicate rows: {int(df.duplicated().sum())}\n"
        f"Distinct order_ids: {int(df['order_id'].nunique())}\n"
        f"Raw region values: {sorted(df['region'].unique().tolist())}\n"
        f"Region casing issues: {int((df['region'] != df['region'].str.title()).sum())}\n\n"
        + schema_df.to_string(index=False)
    )

    stats_df = pd.DataFrame(
        [
            {
                "column_name": col,
                "non_null_count": int(df[col].notna().sum()),
                "mean": round(float(df[col].mean()), 2),
                "median": round(float(df[col].median()), 2),
                "min": round(float(df[col].min()), 2),
                "max": round(float(df[col].max()), 2),
                "std": round(float(df[col].std()), 2),
            }
            for col in numeric_cols
        ]
    )
    stats_out = stats_df.to_string(index=False)

    # SQL verification output
    conn = sqlite3.connect(":memory:")
    df.to_sql("sales_records", conn, index=False, if_exists="replace")
    raw_sql = SQL_PATH.read_text(encoding="utf-8")
    cleaned = "\n".join(line for line in raw_sql.splitlines() if not line.strip().startswith("--"))
    stmts = [s.strip() for s in cleaned.split(";") if s.strip()]
    sql_stats_df = pd.read_sql_query(stmts[5], conn)
    sql_cat_df = pd.read_sql_query(stmts[7], conn)
    conn.close()
    sql_out = (
        "--- Advanced SQL Descriptive Statistics (CTE + Window Functions) ---\n"
        + sql_stats_df.to_string(index=False)
        + "\n\n--- Revenue Breakdown by Product Category (SQL) ---\n"
        + sql_cat_df.to_string(index=False)
    )

    cells = [
        md_cell(
            "# Assignment 1: Load and Explore a Dataset\n\n"
            "**Track:** Data Analytics  \n"
            "**Senior Mentor:** Arjun Mehta  \n"
            "**Tools:** Python / Pandas, SQLite (Advanced SQL), Jupyter Notebook, CSV Data\n\n"
            "## Objective\n"
            "Import a raw sales CSV dataset, inspect total rows, column names, data types, and data quality, "
            "compute descriptive summary statistics (mean, median, min, max) using both **Pandas** and **Advanced SQL**, "
            "and document 3 initial observations."
        ),
        md_cell("## Step 1: Load the Sample CSV Dataset"),
        code_cell(
            "import sqlite3\nfrom pathlib import Path\nimport pandas as pd\n\n"
            "df = pd.read_csv(Path('../data/sales_records.csv'))\n"
            "print(df.head(5).to_string())",
            head_out,
            1,
        ),
        md_cell("## Step 2: Inspect Total Rows, Column Names, Data Types & Quality"),
        code_cell(
            "schema_df = pd.DataFrame({\n"
            "    'column_name': df.columns,\n"
            "    'dtype': [str(df[c].dtype) for c in df.columns],\n"
            "    'non_null_count': [int(df[c].notna().sum()) for c in df.columns],\n"
            "    'null_count': [int(df[c].isna().sum()) for c in df.columns],\n"
            "    'null_pct': [round(float(df[c].isna().mean() * 100), 2) for c in df.columns],\n"
            "    'unique_count': [int(df[c].nunique(dropna=True)) for c in df.columns],\n"
            "})\n"
            "print(f'Total rows: {df.shape[0]}')\n"
            "print(f'Total columns: {df.shape[1]}')\n"
            "print(f'Duplicate rows: {int(df.duplicated().sum())}')\n"
            "print(f'Distinct order_ids: {int(df[\"order_id\"].nunique())}')\n"
            "print(f'Raw region values: {sorted(df[\"region\"].unique().tolist())}')\n"
            "print(f'Region casing issues: {int((df[\"region\"] != df[\"region\"].str.title()).sum())}\\n')\n"
            "print(schema_df.to_string(index=False))",
            inspect_out,
            2,
        ),
        md_cell("## Step 3A: Descriptive Summary Statistics (Pandas)"),
        code_cell(
            "numeric_cols = df.select_dtypes(include='number').columns.tolist()\n"
            "stats_df = pd.DataFrame([\n"
            "    {\n"
            "        'column_name': col,\n"
            "        'non_null_count': int(df[col].notna().sum()),\n"
            "        'mean': round(float(df[col].mean()), 2),\n"
            "        'median': round(float(df[col].median()), 2),\n"
            "        'min': round(float(df[col].min()), 2),\n"
            "        'max': round(float(df[col].max()), 2),\n"
            "        'std': round(float(df[col].std()), 2),\n"
            "    }\n"
            "    for col in numeric_cols\n"
            "])\n"
            "print(stats_df.to_string(index=False))",
            stats_out,
            3,
        ),
        md_cell("## Step 3B: Descriptive Summary Statistics (Advanced SQL via SQLite)"),
        code_cell(
            "conn = sqlite3.connect(':memory:')\n"
            "df.to_sql('sales_records', conn, index=False, if_exists='replace')\n"
            "raw_sql = Path('../sql/exploration_queries.sql').read_text(encoding='utf-8')\n"
            "cleaned = '\\n'.join(l for l in raw_sql.splitlines() if not l.strip().startswith('--'))\n"
            "stmts = [s.strip() for s in cleaned.split(';') if s.strip()]\n"
            "print('--- Advanced SQL Descriptive Statistics (CTE + Window Functions) ---')\n"
            "print(pd.read_sql_query(stmts[5], conn).to_string(index=False))\n"
            "print('\\n--- Revenue Breakdown by Product Category (SQL) ---')\n"
            "print(pd.read_sql_query(stmts[7], conn).to_string(index=False))\n"
            "conn.close()",
            sql_out,
            4,
        ),
        md_cell(
            "## Step 4: 3 Initial Observations (Structure & Data Quality)\n\n"
            "1. **Missing Values Are Concentrated in Optional Fields (`rating` & `discount_pct`):** "
            "Out of 505 rows, `rating` has **78 missing values (15.45%)** and `discount_pct` has **42 missing values (8.32%)**. "
            "All core transactional columns (`order_id`, `order_date`, `customer_id`, `quantity`, `unit_price`, `revenue`) are 100% populated.\n\n"
            "2. **Duplicate Records and Inconsistent Category Casing Require Cleaning Before Aggregation:** "
            "There are **5 exact duplicate order rows** (`ORD-1013`, `ORD-1048`, `ORD-1139`, `ORD-1291`, `ORD-1412`), "
            "reducing distinct orders from 505 to **500**. Additionally, `region` shows **8 unique values instead of 4** "
            "due to lowercase variants (`east`, `north`, `south`, `west`) affecting **23 rows**.\n\n"
            "3. **Right-Skewed Revenue and Bulk-Order Outliers Pull the Mean Far Above the Median:** "
            "For `revenue`, the mean (**6,394.03**) is more than **2.1x higher** than the median (**2,990.48**), "
            "and `unit_price` shows a similar skew (mean **1,789.74** vs. median **864.11**). This is driven by "
            "high-ticket **Furniture** items (avg order value **14,682.69**) and **12 IQR bulk-quantity outliers** (up to 23 units)."
        ),
    ]

    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "version": "3.14",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }

    NB_PATH.parent.mkdir(parents=True, exist_ok=True)
    NB_PATH.write_text(json.dumps(notebook, indent=2), encoding="utf-8")
    print(f"Wrote notebook with {len(cells)} cells to {NB_PATH}")


if __name__ == "__main__":
    main()
