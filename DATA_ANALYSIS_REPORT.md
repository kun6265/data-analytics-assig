# 2026 Sales Performance — 1-Page Data Analysis Report

> **Assignment 3:** Create a Simple Data Analysis Report  
> **Tools:** Google BigQuery Standard SQL, Python (Pandas, Matplotlib, Seaborn)  
> **Prepared by:** Kunal Pal  
> **Print-Ready 1-Page PDF:** [outputs/data_analysis_report_1page.pdf](outputs/data_analysis_report_1page.pdf)  
> **BigQuery Synthesis Queries:** [sql/bigquery_summary_queries.sql](sql/bigquery_summary_queries.sql)

| Total Revenue | Median Order Value | Top Category | Peak / Low Month |
| :---: | :---: | :---: | :---: |
| **₹32.19 Lakh**<br>500 cleaned orders | **₹2,994**<br>Mean: ₹6,437 (skew 2.90) | **Furniture**<br>56.4% of revenue | **Aug / Dec 2026**<br>₹422.6k vs ₹163.9k |

---

## 1. Background

This 1-page report synthesizes FY 2026 transactional sales data (January–December 2026) explored in Python/Pandas and structured for warehouse synthesis in **Google BigQuery SQL**. Before reporting, **505 raw records** were cleaned to **500 unique orders** by removing 5 exact duplicate rows, standardizing 23 lowercase `region` entries (8 → 4 clean regions), and resolving all missing values (`42` null discounts → `0.0%`; `78` null ratings → median `4.1` with provenance flags).

---

## 2. Key Findings & Visual Insights

### Chart 1: Total Revenue by Product Category and Region
![Total Revenue by Product Category and Region](outputs/charts/01_revenue_by_category_region.png)

- **Furniture** generates **₹18.14 Lakh (56.4% of total revenue)**, nearly double **Electronics** (**₹9.50 Lakh**).
- **Accessories** (**₹2.87 Lakh**) and **Office Supplies** (**₹1.68 Lakh**) contribute just **14.1%** of combined revenue.
- **South** leads all regions at **₹9.47 Lakh**, while **West** trails behind East and South in the core Furniture category (**₹327k**).

### Chart 2: Monthly Revenue Trend Over Time (2026)
![Monthly Revenue Trend Over Time](outputs/charts/02_monthly_revenue_trend.png)

- Monthly revenue averages **₹2.68 Lakh**, peaking sharply in **August 2026 at ₹422.6k** (+58% above the monthly average).
- Revenue declines steadily after August to a yearly low of **₹163.9k in December 2026** (-61% from peak).
- The 3-month moving average confirms a strong **Q3 surge** followed by a pronounced **Q4 slowdown**.

> **Distribution Note:** Order values are strongly right-skewed (`skewness = 2.90`). Just **58 high-value orders (>₹15k, max ₹54.8k)** pull the mean (**₹6,437**) more than **2.1×** above the median (**₹2,994**; IQR **₹1,387–₹6,396**). Dashboards should display median alongside mean to avoid distortion.

---

## 3. Top 3 Actionable Business Takeaways

1. **Expand High-Margin Furniture & West Region Growth**  
   Furniture drives **56.4%** of revenue, yet West trails East/South by roughly **₹180k** in that category. Reallocate regional marketing spend and launch targeted Furniture bundle promotions in West to unlock **₹1.5L–₹2.0L** in incremental annual sales.
2. **Smooth the Q4 Revenue Dip with Seasonal Campaigns**  
   Revenue fell **61%** from August’s **₹422.6k** peak to December’s **₹163.9k** low. Launch early Q4 corporate bulk discounts and festive Electronics/Furniture bundles in **October–November** to stabilize end-of-year cash flow.
3. **Enforce Data Hygiene & Track Median KPIs**  
   Prevent silent reporting bias by enforcing deduplication, standardized region enums, and automated validation inside the **BigQuery ingestion pipeline**. Track **median order value (₹2,994)** alongside the mean (**₹6,437**) for accurate revenue planning.

---

## 4. Conclusion

FY 2026 sales reached **₹32.19 Lakh across 500 validated orders**, anchored by strong Furniture and South-region performance and a standout Q3 surge. Addressing West-region Furniture gaps, executing proactive Q4 demand campaigns, and adopting BigQuery-backed data quality checks with median-based KPI tracking provide a clear, data-driven path to predictable growth in FY 2027.
