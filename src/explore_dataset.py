"""Assignment 1: Load and Explore a Dataset (Python/Pandas + Advanced SQL).

Steps covered:
  1. Load the sample CSV dataset (`data/sales_records.csv`).
  2. Inspect total rows, column names, data types, missing values, and duplicates.
  3. Calculate basic summary statistics (mean, median, min, max, std, quartiles)
     for all numeric columns using BOTH Pandas and Advanced SQL (SQLite CTE +
     window functions) and verify that the results match.
  4. Save machine-readable and human-readable outputs to `outputs/`.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "sales_records.csv"
SQL_PATH = ROOT / "sql" / "exploration_queries.sql"
OUTPUT_DIR = ROOT / "outputs"


def load_dataset(path: Path) -> pd.DataFrame:
    """Step 1: Load raw CSV dataset into a Pandas DataFrame."""
    df = pd.read_csv(path)
    return df


def inspect_dataset(df: pd.DataFrame) -> dict[str, object]:
    """Step 2: Inspect shape, column names, data types, missing values, duplicates."""
    null_counts = df.isna().sum()
    null_pcts = (null_counts / len(df) * 100).round(2)

    schema_rows = []
    for col in df.columns:
        schema_rows.append(
            {
                "column_name": col,
                "dtype": str(df[col].dtype),
                "non_null_count": int(df[col].notna().sum()),
                "null_count": int(null_counts[col]),
                "null_pct": float(null_pcts[col]),
                "unique_count": int(df[col].nunique(dropna=True)),
            }
        )

    duplicate_rows = int(df.duplicated().sum())
    region_casing_issues = int((df["region"] != df["region"].str.title()).sum())
    q3_qty = float(df["quantity"].quantile(0.75))
    q1_qty = float(df["quantity"].quantile(0.25))
    iqr_qty = q3_qty - q1_qty
    bulk_outliers = int((df["quantity"] > q3_qty + 1.5 * iqr_qty).sum())

    return {
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "duplicate_rows": duplicate_rows,
        "distinct_orders": int(df["order_id"].nunique()),
        "region_casing_issues": region_casing_issues,
        "region_raw_values": sorted(df["region"].dropna().unique().tolist()),
        "quantity_bulk_outliers": bulk_outliers,
        "schema": schema_rows,
    }


def compute_pandas_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Step 3a: Compute descriptive statistics for numeric columns via Pandas."""
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    records = []
    for col in numeric_cols:
        series = df[col].dropna()
        records.append(
            {
                "column_name": col,
                "non_null_count": int(series.count()),
                "mean": round(float(series.mean()), 2),
                "median": round(float(series.median()), 2),
                "min": round(float(series.min()), 2),
                "max": round(float(series.max()), 2),
                "std": round(float(series.std()), 2),
                "q1": round(float(series.quantile(0.25)), 2),
                "q3": round(float(series.quantile(0.75)), 2),
            }
        )
    return pd.DataFrame(records)


def run_sql_verification(df: pd.DataFrame, sql_path: Path) -> dict[str, pd.DataFrame]:
    """Step 3b: Load DataFrame into SQLite and execute Advanced SQL queries."""
    conn = sqlite3.connect(":memory:")
    try:
        df.to_sql("sales_records", conn, index=False, if_exists="replace")

        raw_sql = sql_path.read_text(encoding="utf-8")
        # Strip SQL line comments and split on ';' to isolate executable statements
        cleaned_lines = [
            line for line in raw_sql.splitlines() if not line.strip().startswith("--")
        ]
        cleaned_sql = "\n".join(cleaned_lines)
        statements = [
            stmt.strip()
            for stmt in cleaned_sql.split(";")
            if stmt.strip()
        ]

        results: dict[str, pd.DataFrame] = {}
        labels = [
            "overview",
            "schema",
            "preview",
            "null_audit",
            "duplicates",
            "summary_stats_sql",
            "region_casing",
            "category_revenue",
        ]
        for label, stmt in zip(labels, statements):
            results[label] = pd.read_sql_query(stmt, conn)
        return results
    finally:
        conn.close()


def format_markdown_table(df: pd.DataFrame) -> str:
    """Render a DataFrame as a clean GitHub-flavored Markdown table."""
    cols = list(df.columns)
    header = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join(["---"] * len(cols)) + " |"
    body_lines = [
        "| " + " | ".join(str(v) for v in row) + " |"
        for row in df.itertuples(index=False, name=None)
    ]
    return "\n".join([header, sep, *body_lines])


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Step 1: Load
    df = load_dataset(DATA_PATH)
    print("=== STEP 1: LOAD DATASET ===")
    print(f"Loaded: {DATA_PATH.relative_to(ROOT)}")
    print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns\n")

    # Step 2: Inspect
    inspection = inspect_dataset(df)
    schema_df = pd.DataFrame(inspection["schema"])
    print("=== STEP 2: INSPECT SCHEMA & DATA QUALITY ===")
    print(schema_df.to_string(index=False))
    print(f"\nDuplicate rows: {inspection['duplicate_rows']}")
    print(f"Distinct order_ids: {inspection['distinct_orders']}")
    print(f"Region casing inconsistencies: {inspection['region_casing_issues']}")
    print(f"Raw region values: {inspection['region_raw_values']}")
    print(f"Quantity IQR outliers (bulk orders): {inspection['quantity_bulk_outliers']}\n")

    # Step 3a: Pandas summary statistics
    stats_df = compute_pandas_stats(df)
    print("=== STEP 3A: DESCRIPTIVE STATISTICS (PANDAS) ===")
    print(stats_df.to_string(index=False))
    print()

    # Step 3b: Advanced SQL verification
    sql_results = run_sql_verification(df, SQL_PATH)
    sql_stats = sql_results["summary_stats_sql"]
    print("=== STEP 3B: DESCRIPTIVE STATISTICS (ADVANCED SQL) ===")
    print(sql_stats.to_string(index=False))
    print()

    # Cross-check Pandas vs SQL (mean, median, min, max)
    merged = stats_df.merge(sql_stats, on="column_name", suffixes=("_pd", "_sql"))
    mismatches = 0
    for _, r in merged.iterrows():
        for pd_col, sql_col in [
            ("mean", "mean_val"),
            ("median", "median_val"),
            ("min", "min_val"),
            ("max", "max_val"),
        ]:
            if abs(float(r[pd_col]) - float(r[sql_col])) > 0.01:
                mismatches += 1
                print(f"MISMATCH on {r['column_name']}.{pd_col}: {r[pd_col]} vs {r[sql_col]}")
    print(f"Pandas vs SQL cross-check: {mismatches} mismatches found.\n")

    print("=== CATEGORY REVENUE BREAKDOWN (SQL) ===")
    print(sql_results["category_revenue"].to_string(index=False))
    print()

    print("=== DUPLICATE ORDERS (SQL) ===")
    print(sql_results["duplicates"].to_string(index=False))
    print()

    # Save artifacts
    stats_df.to_csv(OUTPUT_DIR / "summary_stats.csv", index=False)
    schema_df.to_csv(OUTPUT_DIR / "schema_inspection.csv", index=False)
    sql_results["category_revenue"].to_csv(OUTPUT_DIR / "category_revenue.csv", index=False)
    sql_results["duplicates"].to_csv(OUTPUT_DIR / "duplicate_orders.csv", index=False)

    summary_json = {
        "total_rows": inspection["total_rows"],
        "total_columns": inspection["total_columns"],
        "duplicate_rows": inspection["duplicate_rows"],
        "distinct_orders": inspection["distinct_orders"],
        "region_casing_issues": inspection["region_casing_issues"],
        "region_raw_values": inspection["region_raw_values"],
        "quantity_bulk_outliers": inspection["quantity_bulk_outliers"],
        "pandas_sql_mismatches": mismatches,
        "schema": inspection["schema"],
        "summary_stats": stats_df.to_dict(orient="records"),
        "category_revenue": sql_results["category_revenue"].to_dict(orient="records"),
        "duplicate_orders": sql_results["duplicates"].to_dict(orient="records"),
    }
    (OUTPUT_DIR / "exploration_summary.json").write_text(
        json.dumps(summary_json, indent=2), encoding="utf-8"
    )

    report_md = f"""# Dataset Exploration Summary Report

- **Source file:** `data/sales_records.csv`
- **Total rows:** {inspection['total_rows']} ({inspection['distinct_orders']} distinct orders + {inspection['duplicate_rows']} exact duplicates)
- **Total columns:** {inspection['total_columns']}
- **Pandas vs SQL cross-check:** {mismatches} mismatches

## Schema & Missing Value Inspection

{format_markdown_table(schema_df)}

## Descriptive Summary Statistics (Numeric Columns)

{format_markdown_table(stats_df)}

## Revenue Breakdown by Product Category (SQL)

{format_markdown_table(sql_results['category_revenue'])}

## Exact Duplicate Orders Detected (SQL)

{format_markdown_table(sql_results['duplicates'])}
"""
    (OUTPUT_DIR / "summary_report.md").write_text(report_md, encoding="utf-8")
    print(f"Saved reports to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
