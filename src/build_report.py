"""Assignment 3: Build a polished 1-page A4 Data Analysis Report (PDF + PNG preview).

Synthesizes Assignment 1 (exploration) and Assignment 2 (cleaning + charts) into
an executive stakeholder-ready single page with:
  - Header banner & metadata
  - 4 KPI snapshot cards
  - Background section
  - Key Findings section with the 2 best embedded charts & explanatory bullets
  - Top 3 Actionable Business Takeaways
  - Conclusion & footer
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

ROOT = Path(__file__).resolve().parent.parent
CHART_1 = ROOT / "outputs" / "charts" / "01_revenue_by_category_region.png"
CHART_2 = ROOT / "outputs" / "charts" / "02_monthly_revenue_trend.png"
PDF_OUT = ROOT / "outputs" / "data_analysis_report_1page.pdf"
PNG_OUT = ROOT / "outputs" / "data_analysis_report_1page.png"

# Theme palette
NAVY = "#0F172A"
INDIGO = "#3730A3"
BLUE = "#2563EB"
TEAL = "#0F766E"
AMBER = "#B45309"
SLATE_700 = "#334155"
SLATE_500 = "#64748B"
BORDER = "#CBD5E1"
BG_LIGHT = "#F8FAFC"
BG_INDIGO = "#EEF2FF"
BG_TEAL = "#F0FDFA"
BG_AMBER = "#FFFBEB"


def draw_rounded_box(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    facecolor: str = BG_LIGHT,
    edgecolor: str = BORDER,
    lw: float = 0.8,
    radius: float = 0.008,
) -> None:
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=lw,
        transform=ax.transAxes,
    )
    ax.add_patch(patch)


def main() -> None:
    # Exact A4 portrait size (inches)
    fig = plt.figure(figsize=(8.27, 11.69), dpi=200, facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # ── 1. HEADER BANNER ───────────────────────────────────────────────────────
    ax.add_patch(Rectangle((0, 0.905), 1, 0.095, facecolor=NAVY, transform=ax.transAxes))
    ax.add_patch(Rectangle((0, 0.900), 1, 0.005, facecolor=BLUE, transform=ax.transAxes))

    ax.text(
        0.045, 0.962,
        "2026 SALES PERFORMANCE — DATA ANALYSIS REPORT",
        fontsize=13.6, fontweight="bold", color="white", family="DejaVu Sans",
    )
    ax.text(
        0.045, 0.935,
        "1-Page Executive Summary  |  Python (Pandas, Matplotlib, Seaborn) & BigQuery SQL  |  FY 2026 (Jan–Dec)",
        fontsize=8.2, color="#CBD5E1", family="DejaVu Sans",
    )
    ax.text(
        0.955, 0.962,
        "ASSIGNMENT 3",
        fontsize=8.0, fontweight="bold", color="#93C5FD", ha="right", family="DejaVu Sans",
    )
    ax.text(
        0.955, 0.935,
        "Prepared by: Kunal Pal",
        fontsize=8.0, color="#E2E8F0", ha="right", family="DejaVu Sans",
    )

    # ── 2. KPI SNAPSHOT CARDS ──────────────────────────────────────────────────
    kpis = [
        ("TOTAL REVENUE", "₹32.19 Lakh", "500 cleaned orders", BLUE),
        ("MEDIAN ORDER VALUE", "₹2,994", "Mean: ₹6,437 (skew 2.9)", INDIGO),
        ("TOP CATEGORY", "Furniture", "56.4% of revenue", TEAL),
        ("PEAK / LOW MONTH", "Aug / Dec", "₹422.6k vs ₹163.9k", AMBER),
    ]
    card_w = 0.214
    gap = 0.018
    start_x = 0.045
    card_y = 0.818
    card_h = 0.066

    for i, (label, value, sub, accent) in enumerate(kpis):
        cx = start_x + i * (card_w + gap)
        draw_rounded_box(ax, cx, card_y, card_w, card_h, facecolor=BG_LIGHT, edgecolor=BORDER, lw=0.7)
        ax.add_patch(Rectangle((cx, card_y + card_h - 0.005), card_w, 0.005, facecolor=accent, transform=ax.transAxes))
        ax.text(cx + 0.014, card_y + 0.045, label, fontsize=6.4, fontweight="bold", color=SLATE_500)
        ax.text(cx + 0.014, card_y + 0.023, value, fontsize=11.5, fontweight="bold", color=NAVY)
        ax.text(cx + 0.014, card_y + 0.007, sub, fontsize=6.6, color=SLATE_700)

    # ── 3. BACKGROUND SECTION ──────────────────────────────────────────────────
    ax.text(0.045, 0.793, "1. BACKGROUND", fontsize=10.0, fontweight="bold", color=NAVY)
    ax.plot([0.045, 0.955], [0.786, 0.786], color=BLUE, lw=1.2, transform=ax.transAxes)
    bg_text = (
        "This report synthesizes FY 2026 transactional sales data (Jan–Dec 2026) originally explored in Pandas/SQLite "
        "and modeled for synthesis in\n"
        "Google BigQuery SQL. Prior to analysis, 505 raw records were cleaned to 500 unique orders by removing 5 exact "
        "duplicates, standardizing\n"
        "23 lowercase region entries (8 → 4 regions), and handling missing values (42 null discounts → 0.0%; "
        "78 null ratings → median 4.1 with flags)."
    )
    ax.text(0.045, 0.777, bg_text, fontsize=7.6, color=SLATE_700, va="top", linespacing=1.45)

    # ── 4. KEY FINDINGS + 2 EMBEDDED CHARTS ────────────────────────────────────
    ax.text(0.045, 0.706, "2. KEY FINDINGS & VISUAL INSIGHTS", fontsize=10.0, fontweight="bold", color=NAVY)
    ax.plot([0.045, 0.955], [0.699, 0.699], color=BLUE, lw=1.2, transform=ax.transAxes)

    # Embed Chart 1 (Left) & Chart 2 (Right) side by side cleanly
    img1 = mpimg.imread(str(CHART_1))
    img2 = mpimg.imread(str(CHART_2))

    # Chart frames
    draw_rounded_box(ax, 0.045, 0.458, 0.445, 0.228, facecolor="white", edgecolor=BORDER, lw=0.8)
    draw_rounded_box(ax, 0.510, 0.458, 0.445, 0.228, facecolor="white", edgecolor=BORDER, lw=0.8)

    ax_c1 = fig.add_axes([0.052, 0.466, 0.431, 0.212])
    ax_c1.imshow(img1)
    ax_c1.axis("off")

    ax_c2 = fig.add_axes([0.517, 0.466, 0.431, 0.212])
    ax_c2.imshow(img2)
    ax_c2.axis("off")

    # Explanatory bullets beneath each chart
    c1_title = "Category & Region Mix (Chart 1)"
    c1_bullets = (
        "• Furniture generates ₹18.14L (56.4% of total\n"
        "  revenue), nearly double Electronics (₹9.50L).\n"
        "• Accessories (₹2.87L) & Office Supplies (₹1.68L)\n"
        "  contribute just 14.1% combined revenue.\n"
        "• South leads regions at ₹9.47L; West trails in\n"
        "  the core Furniture category (₹327k)."
    )
    ax.text(0.048, 0.444, c1_title, fontsize=8.0, fontweight="bold", color=INDIGO)
    ax.text(0.048, 0.430, c1_bullets, fontsize=7.3, color=SLATE_700, va="top", linespacing=1.42)

    c2_title = "Monthly Seasonality & Trend (Chart 2)"
    c2_bullets = (
        "• Monthly revenue averages ₹2.68L with a sharp\n"
        "  peak in August 2026 (₹422.6k, +58% vs. avg).\n"
        "• Revenue drops steadily post-August to a yearly\n"
        "  low of ₹163.9k in December 2026.\n"
        "• The 3-month moving average confirms a strong\n"
        "  Q3 surge followed by a pronounced Q4 slowdown."
    )
    ax.text(0.513, 0.444, c2_title, fontsize=8.0, fontweight="bold", color=BLUE)
    ax.text(0.513, 0.430, c2_bullets, fontsize=7.3, color=SLATE_700, va="top", linespacing=1.42)

    # Secondary statistical finding strip
    draw_rounded_box(ax, 0.045, 0.296, 0.910, 0.036, facecolor=BG_INDIGO, edgecolor="#C7D2FE", lw=0.7)
    ax.text(
        0.058, 0.314,
        "Distribution Note:  Order values are strongly right-skewed (skewness = 2.90). Just 58 high-value orders (>₹15k, max ₹54.8k) pull the "
        "mean (₹6,437)\nmore than 2.1× above the median (₹2,994; IQR ₹1,387–₹6,396). KPI dashboards should track median alongside mean to avoid distortion.",
        fontsize=6.9, color="#1E1B4B", va="center", linespacing=1.35,
    )

    # ── 5. TOP 3 ACTIONABLE BUSINESS TAKEAWAYS ─────────────────────────────────
    ax.text(0.045, 0.281, "3. TOP 3 ACTIONABLE BUSINESS TAKEAWAYS", fontsize=10.0, fontweight="bold", color=NAVY)
    ax.plot([0.045, 0.955], [0.274, 0.274], color=TEAL, lw=1.2, transform=ax.transAxes)

    takeaways = [
        (
            "1",
            "Expand High-Margin Furniture & West Region Growth",
            "Furniture drives 56.4% of revenue, yet West trails East/South by ~₹180k in that category.\n"
            "Reallocate regional marketing budget and launch bundle offers in West to unlock ₹1.5L–₹2.0L incremental sales.",
            TEAL,
            BG_TEAL,
        ),
        (
            "2",
            "Smooth Q4 Revenue Dip with Seasonal Campaigns",
            "Revenue fell 61% from August's ₹422.6k peak to December's ₹163.9k low. Launch early Q4 corporate\n"
            "bulk discounts and festive Electronics/Furniture bundles in Oct–Nov to stabilize year-end cash flow.",
            BLUE,
            BG_LIGHT,
        ),
        (
            "3",
            "Enforce Data Hygiene & Track Median KPIs",
            "Prevent reporting bias by enforcing deduplication, region enums, and automated validation in the\n"
            "BigQuery ingestion pipeline. Track median order value (₹2,994) alongside mean (₹6,437) for planning.",
            AMBER,
            BG_AMBER,
        ),
    ]

    ty = 0.214
    th = 0.050
    tgap = 0.009
    for num, heading, body, accent, bg in takeaways:
        draw_rounded_box(ax, 0.045, ty, 0.910, th, facecolor=bg, edgecolor=BORDER, lw=0.6)
        ax.add_patch(Rectangle((0.045, ty), 0.006, th, facecolor=accent, transform=ax.transAxes))
        # Badge
        ax.text(
            0.068, ty + th / 2, num,
            fontsize=9.5, fontweight="bold", color="white", ha="center", va="center",
            bbox=dict(boxstyle="circle,pad=0.3", facecolor=accent, edgecolor="none"),
        )
        ax.text(0.095, ty + 0.036, heading, fontsize=8.0, fontweight="bold", color=NAVY, va="center")
        ax.text(0.095, ty + 0.015, body, fontsize=6.9, color=SLATE_700, va="center", linespacing=1.34)
        ty -= (th + tgap)

    # ── 6. CONCLUSION ──────────────────────────────────────────────────────────
    ax.text(0.045, 0.082, "4. CONCLUSION", fontsize=10.0, fontweight="bold", color=NAVY)
    ax.plot([0.045, 0.955], [0.075, 0.075], color=BLUE, lw=1.2, transform=ax.transAxes)
    conclusion = (
        "FY 2026 sales reached ₹32.19 Lakh across 500 validated orders, anchored by strong Furniture and South-region performance\n"
        "and a standout Q3 surge. Addressing West-region Furniture gaps, running proactive Q4 demand campaigns, and adopting\n"
        "BigQuery-backed data quality checks with median-based KPIs create a clear path to predictable growth in FY 2027."
    )
    ax.text(0.045, 0.066, conclusion, fontsize=7.4, color=SLATE_700, va="top", linespacing=1.45)

    # ── 7. FOOTER ──────────────────────────────────────────────────────────────
    ax.plot([0.045, 0.955], [0.022, 0.022], color=BORDER, lw=0.7, transform=ax.transAxes)
    ax.text(
        0.045, 0.011,
        "Data Sources: data/sales_records_cleaned.csv  |  sql/bigquery_summary_queries.sql  |  github.com/kun6265/data-analytics-assig",
        fontsize=6.5, color=SLATE_500,
    )
    ax.text(0.955, 0.011, "Page 1 of 1", fontsize=6.5, color=SLATE_500, ha="right")

    PDF_OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(PDF_OUT, format="pdf", facecolor="white")
    fig.savefig(PNG_OUT, format="png", dpi=180, facecolor="white")
    plt.close(fig)
    print(f"Saved PDF report to: {PDF_OUT}")
    print(f"Saved PNG preview to: {PNG_OUT}")


if __name__ == "__main__":
    main()
