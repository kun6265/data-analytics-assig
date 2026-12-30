"""Assignment 2: Data Cleaning & Exploratory Visualization.

Steps covered:
  1. Identify and handle missing, null, duplicate, and formatting issues in
     `data/sales_records.csv`, saving the cleaned dataset to
     `data/sales_records_cleaned.csv` plus a before/after audit log.
  2. Create 3 well-formatted exploratory charts in `outputs/charts/`:
       - 01_revenue_by_category_region.png  (Grouped Bar Chart)
       - 02_monthly_revenue_trend.png       (Line Chart + 3-Month Moving Average)
       - 03_revenue_distribution.png        (Histogram + KDE + Mean/Median)
  3. Ensure every chart has clear titles, labeled X/Y axes, and visible legends.
  4. Save chart metrics to `outputs/cleaning_summary.json` for accurate write-ups.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "data" / "sales_records.csv"
CLEAN_PATH = ROOT / "data" / "sales_records_cleaned.csv"
OUT_DIR = ROOT / "outputs"
CHART_DIR = OUT_DIR / "charts"

# Cohesive, colorblind-friendly palette
REGION_COLORS = {
    "East": "#2563EB",
    "North": "#10B981",
    "South": "#F59E0B",
    "West": "#7C3AED",
}


def clean_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, object]]:
    """Identify and handle duplicates, casing inconsistencies, and missing values."""
    before_rows = int(len(df))
    before_nulls = {col: int(df[col].isna().sum()) for col in df.columns}
    before_dupes = int(df.duplicated().sum())
    before_regions = sorted(df["region"].dropna().unique().tolist())
    region_casing_fixed = int((df["region"] != df["region"].str.strip().str.title()).sum())

    clean = df.copy()

    # 1. Remove exact duplicate rows (keep first occurrence)
    clean = clean.drop_duplicates(keep="first").reset_index(drop=True)

    # 2. Standardize text formatting (trim whitespace + title case)
    for col in ("region", "customer_segment", "product_category", "payment_method"):
        clean[col] = clean[col].astype(str).str.strip()
    clean["region"] = clean["region"].str.title()

    # 3. Parse order_date to datetime for time-series analysis
    clean["order_date"] = pd.to_datetime(clean["order_date"], errors="coerce")

    # 4. Handle missing values transparently with provenance flags
    clean["has_rating"] = clean["rating"].notna()
    clean["discount_was_missing"] = clean["discount_pct"].isna()

    # Missing discount_pct -> 0.0 (verified no discount applied in revenue calculation)
    clean["discount_pct"] = clean["discount_pct"].fillna(0.0)

    # Missing rating -> median rating (preserves overall central tendency; flag kept)
    rating_median = round(float(clean["rating"].median()), 1)
    clean["rating"] = clean["rating"].fillna(rating_median)

    # Derive helper column for monthly trend analysis
    clean["order_month"] = clean["order_date"].dt.to_period("M").astype(str)

    # Recompute revenue check to ensure mathematical consistency
    expected_revenue = (
        clean["quantity"] * clean["unit_price"] * (1 - clean["discount_pct"] / 100.0)
    ).round(2)
    revenue_mismatches = int((clean["revenue"] - expected_revenue).abs().gt(0.05).sum())

    # Format order_date back to ISO string for clean CSV output
    clean_export = clean.copy()
    clean_export["order_date"] = clean_export["order_date"].dt.strftime("%Y-%m-%d")
    clean_export.to_csv(CLEAN_PATH, index=False)

    after_nulls = {col: int(clean_export[col].isna().sum()) for col in clean_export.columns}
    summary = {
        "before_rows": before_rows,
        "after_rows": int(len(clean_export)),
        "duplicates_removed": before_dupes,
        "region_casing_fixed": region_casing_fixed,
        "before_regions": before_regions,
        "after_regions": sorted(clean_export["region"].unique().tolist()),
        "before_null_discount": before_nulls["discount_pct"],
        "before_null_rating": before_nulls["rating"],
        "rating_median_imputed": rating_median,
        "after_total_nulls": int(sum(after_nulls.values())),
        "revenue_formula_mismatches": revenue_mismatches,
        "date_min": str(clean_export["order_date"].min()),
        "date_max": str(clean_export["order_date"].max()),
        "total_revenue": round(float(clean["revenue"].sum()), 2),
        "mean_revenue": round(float(clean["revenue"].mean()), 2),
        "median_revenue": round(float(clean["revenue"].median()), 2),
        "q1_revenue": round(float(clean["revenue"].quantile(0.25)), 2),
        "q3_revenue": round(float(clean["revenue"].quantile(0.75)), 2),
    }
    return clean, summary


def configure_style() -> None:
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.titlesize": 14,
            "axes.titleweight": "bold",
            "axes.labelsize": 11,
            "axes.edgecolor": "#CBD5E1",
            "grid.color": "#E2E8F0",
            "grid.linestyle": "--",
            "grid.linewidth": 0.7,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
        }
    )


def chart_category_region(df: pd.DataFrame) -> dict[str, object]:
    """Chart 1: Grouped Bar Chart — Total Revenue by Product Category & Region."""
    pivot = (
        df.pivot_table(
            index="product_category",
            columns="region",
            values="revenue",
            aggfunc="sum",
            fill_value=0,
        )
        .reindex(columns=["East", "North", "South", "West"])
    )
    cat_totals = pivot.sum(axis=1).sort_values(ascending=False)
    pivot = pivot.loc[cat_totals.index]

    fig, ax = plt.subplots(figsize=(10.5, 6))
    x = range(len(pivot.index))
    width = 0.19
    offsets = [-1.5 * width, -0.5 * width, 0.5 * width, 1.5 * width]

    for region, offset in zip(pivot.columns, offsets):
        bars = ax.bar(
            [i + offset for i in x],
            pivot[region].values / 1000.0,
            width=width,
            label=region,
            color=REGION_COLORS[region],
            edgecolor="white",
            linewidth=0.6,
        )
        for bar in bars:
            height = bar.get_height()
            if height > 0:
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    height + 8,
                    f"{height:.0f}k",
                    ha="center",
                    va="bottom",
                    fontsize=7.2,
                    color="#334155",
                )

    ax.set_xticks(list(x))
    ax.set_xticklabels(pivot.index, fontsize=10.5, fontweight="bold")
    ax.set_xlabel("Product Category", labelpad=8)
    ax.set_ylabel("Total Revenue (₹ Thousands)", labelpad=8)
    ax.set_title("Total Revenue by Product Category and Region (Cleaned Data)", pad=14)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"₹{v:,.0f}k"))
    ax.set_ylim(0, max(pivot.values.max() / 1000.0 * 1.18, 100))
    ax.legend(title="Region", loc="upper right", frameon=True, facecolor="white", edgecolor="#CBD5E1")
    sns.despine(ax=ax, top=True, right=True)
    fig.tight_layout()

    out_path = CHART_DIR / "01_revenue_by_category_region.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)

    top_cat = str(cat_totals.index[0])
    top_cat_val = round(float(cat_totals.iloc[0]), 2)
    low_cat = str(cat_totals.index[-1])
    low_cat_val = round(float(cat_totals.iloc[-1]), 2)
    top_region_totals = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    return {
        "file": str(out_path.relative_to(ROOT)),
        "top_category": top_cat,
        "top_category_revenue": top_cat_val,
        "top_category_share_pct": round(top_cat_val / float(cat_totals.sum()) * 100, 1),
        "lowest_category": low_cat,
        "lowest_category_revenue": low_cat_val,
        "top_region": str(top_region_totals.index[0]),
        "top_region_revenue": round(float(top_region_totals.iloc[0]), 2),
        "category_totals": {k: round(float(v), 2) for k, v in cat_totals.items()},
    }


def chart_monthly_trend(df: pd.DataFrame) -> dict[str, object]:
    """Chart 2: Line Chart — Monthly Revenue Trend Over Time + 3-Month Moving Avg."""
    monthly = (
        df.groupby("order_month", as_index=False)["revenue"]
        .sum()
        .sort_values("order_month")
    )
    monthly["moving_avg_3m"] = monthly["revenue"].rolling(window=3, min_periods=1).mean()
    monthly["month_label"] = pd.to_datetime(monthly["order_month"] + "-01").dt.strftime("%b %Y")

    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    x = list(range(len(monthly)))
    rev_k = monthly["revenue"].values / 1000.0
    ma_k = monthly["moving_avg_3m"].values / 1000.0

    ax.plot(
        x,
        rev_k,
        marker="o",
        linewidth=2.4,
        markersize=7,
        color="#2563EB",
        label="Monthly Total Revenue",
    )
    ax.fill_between(x, rev_k, alpha=0.10, color="#2563EB")
    ax.plot(
        x,
        ma_k,
        linestyle="--",
        linewidth=2.1,
        color="#F59E0B",
        label="3-Month Moving Average",
    )

    # Annotate peak and trough months
    peak_idx = int(monthly["revenue"].idxmax())
    low_idx = int(monthly["revenue"].idxmin())
    ax.annotate(
        f"Peak: ₹{rev_k[peak_idx]:,.1f}k\n({monthly.loc[peak_idx, 'month_label']})",
        xy=(peak_idx, rev_k[peak_idx]),
        xytext=(peak_idx, rev_k[peak_idx] + max(rev_k) * 0.10),
        ha="center",
        fontsize=8.5,
        fontweight="bold",
        color="#1E3A8A",
        arrowprops=dict(arrowstyle="->", color="#1E3A8A", lw=1.0),
    )
    ax.annotate(
        f"Low: ₹{rev_k[low_idx]:,.1f}k\n({monthly.loc[low_idx, 'month_label']})",
        xy=(low_idx, rev_k[low_idx]),
        xytext=(low_idx, max(rev_k[low_idx] - max(rev_k) * 0.18, 10)),
        ha="center",
        fontsize=8.5,
        fontweight="bold",
        color="#9A3412",
        arrowprops=dict(arrowstyle="->", color="#9A3412", lw=1.0),
    )

    ax.set_xticks(x)
    ax.set_xticklabels(monthly["month_label"], rotation=30, ha="right", fontsize=9.5)
    ax.set_xlabel("Order Month (2026)", labelpad=8)
    ax.set_ylabel("Total Revenue (₹ Thousands)", labelpad=8)
    ax.set_title("Monthly Revenue Trend Over Time with 3-Month Moving Average", pad=14)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"₹{v:,.0f}k"))
    ax.set_ylim(0, max(rev_k) * 1.28)
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#CBD5E1")
    sns.despine(ax=ax, top=True, right=True)
    fig.tight_layout()

    out_path = CHART_DIR / "02_monthly_revenue_trend.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)

    return {
        "file": str(out_path.relative_to(ROOT)),
        "months_count": int(len(monthly)),
        "peak_month": str(monthly.loc[peak_idx, "month_label"]),
        "peak_revenue": round(float(monthly.loc[peak_idx, "revenue"]), 2),
        "lowest_month": str(monthly.loc[low_idx, "month_label"]),
        "lowest_revenue": round(float(monthly.loc[low_idx, "revenue"]), 2),
        "avg_monthly_revenue": round(float(monthly["revenue"].mean()), 2),
    }


def chart_revenue_distribution(df: pd.DataFrame) -> dict[str, object]:
    """Chart 3: Histogram + KDE — Order Revenue Distribution with Mean/Median/IQR."""
    rev_k = df["revenue"] / 1000.0
    mean_k = float(rev_k.mean())
    median_k = float(rev_k.median())
    q1_k = float(rev_k.quantile(0.25))
    q3_k = float(rev_k.quantile(0.75))
    high_value_orders = int((df["revenue"] > 15000).sum())

    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    ax.axvspan(q1_k, q3_k, color="#E0E7FF", alpha=0.55, label=f"IQR (₹{q1_k:.1f}k – ₹{q3_k:.1f}k)")
    sns.histplot(
        rev_k,
        bins=28,
        kde=True,
        color="#0D9488",
        edgecolor="white",
        alpha=0.72,
        linewidth=0.6,
        line_kws={"linewidth": 2.2, "color": "#115E59"},
        label="Order Count & Density Curve",
        ax=ax,
    )
    ax.axvline(
        median_k,
        color="#2563EB",
        linestyle="-",
        linewidth=2.2,
        label=f"Median Revenue (₹{median_k:,.2f}k)",
    )
    ax.axvline(
        mean_k,
        color="#DC2626",
        linestyle="--",
        linewidth=2.2,
        label=f"Mean Revenue (₹{mean_k:,.2f}k)",
    )

    ax.set_xlabel("Order Revenue (₹ Thousands)", labelpad=8)
    ax.set_ylabel("Number of Orders", labelpad=8)
    ax.set_title("Order Revenue Distribution: Right-Skewness, Mean vs. Median & IQR", pad=14)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"₹{v:,.0f}k"))
    ax.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="#CBD5E1")
    sns.despine(ax=ax, top=True, right=True)
    fig.tight_layout()

    out_path = CHART_DIR / "03_revenue_distribution.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)

    return {
        "file": str(out_path.relative_to(ROOT)),
        "mean_revenue": round(float(df["revenue"].mean()), 2),
        "median_revenue": round(float(df["revenue"].median()), 2),
        "q1_revenue": round(float(df["revenue"].quantile(0.25)), 2),
        "q3_revenue": round(float(df["revenue"].quantile(0.75)), 2),
        "max_revenue": round(float(df["revenue"].max()), 2),
        "skewness": round(float(df["revenue"].skew()), 2),
        "orders_above_15k": high_value_orders,
    }


def write_cleaning_report(summary: dict[str, object]) -> None:
    report = f"""# Data Cleaning Report (Before vs. After)

- **Raw input:** `data/sales_records.csv`
- **Cleaned output:** `data/sales_records_cleaned.csv`

| Check | Before Cleaning | Action Taken | After Cleaning |
| --- | ---: | --- | ---: |
| Total rows | {summary['before_rows']} | Removed {summary['duplicates_removed']} exact duplicates | {summary['after_rows']} |
| Duplicate rows | {summary['duplicates_removed']} | `drop_duplicates(keep='first')` | 0 |
| Missing `discount_pct` | {summary['before_null_discount']} | Filled with `0.0` + added `discount_was_missing` flag | 0 |
| Missing `rating` | {summary['before_null_rating']} | Imputed median (`{summary['rating_median_imputed']}`) + added `has_rating` flag | 0 |
| Total null cells | {summary['before_null_discount'] + summary['before_null_rating']} | Handled all nulls with provenance flags | {summary['after_total_nulls']} |
| `region` unique values | {len(summary['before_regions'])} | Standardized casing (`strip().title()`), fixed {summary['region_casing_fixed']} rows | {len(summary['after_regions'])} |
| Revenue formula check | — | Verified `quantity * unit_price * (1 - discount_pct/100)` | {summary['revenue_formula_mismatches']} mismatches |

## Date Coverage & Cleaned Revenue Totals
- **Order date range:** {summary['date_min']} to {summary['date_max']}
- **Total revenue (deduplicated):** ₹{summary['total_revenue']:,.2f}
- **Mean order revenue:** ₹{summary['mean_revenue']:,.2f}
- **Median order revenue:** ₹{summary['median_revenue']:,.2f}
- **IQR (Q1 – Q3):** ₹{summary['q1_revenue']:,.2f} – ₹{summary['q3_revenue']:,.2f}
"""
    (OUT_DIR / "cleaning_report.md").write_text(report, encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    configure_style()

    raw_df = pd.read_csv(RAW_PATH)
    clean_df, clean_summary = clean_dataset(raw_df)
    write_cleaning_report(clean_summary)

    c1 = chart_category_region(clean_df)
    c2 = chart_monthly_trend(clean_df)
    c3 = chart_revenue_distribution(clean_df)

    full_summary = {
        "cleaning": clean_summary,
        "chart_1_category_region": c1,
        "chart_2_monthly_trend": c2,
        "chart_3_revenue_distribution": c3,
    }
    (OUT_DIR / "cleaning_summary.json").write_text(
        json.dumps(full_summary, indent=2), encoding="utf-8"
    )
    print(json.dumps(full_summary, indent=2))


if __name__ == "__main__":
    main()
