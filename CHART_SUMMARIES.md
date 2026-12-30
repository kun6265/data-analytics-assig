# Exploratory Chart Trend Summaries

**Dataset:** `data/sales_records_cleaned.csv` (500 unique rows, 0 nulls, 0 duplicates)  
**Cleaning Log:** [outputs/cleaning_report.md](outputs/cleaning_report.md)

---

## Chart 1: Total Revenue by Product Category and Region (Grouped Bar Chart)
![Total Revenue by Product Category and Region](outputs/charts/01_revenue_by_category_region.png)

**Primary Trend Summary (3 sentences):**  
**Furniture** dominates overall sales, generating **₹18.14 lakh (56.4% of total revenue)** across all regions, followed by **Electronics** at **₹9.50 lakh**. By contrast, **Accessories** (**₹2.87 lakh**) and **Office Supplies** (**₹1.68 lakh**) contribute a much smaller share despite comparable order volumes. Regionally, **South** leads total revenue (**₹9.47 lakh**), driven by strong performance in both Electronics and Furniture, while **West** trails behind in the top category.

---

## Chart 2: Monthly Revenue Trend Over Time (Line Chart + 3-Month Moving Average)
![Monthly Revenue Trend Over Time](outputs/charts/02_monthly_revenue_trend.png)

**Primary Trend Summary (3 sentences):**  
Monthly revenue averages **₹2.68 lakh** across the 12 months of 2026 but fluctuates noticeably, showing a modest spring rise in March–April followed by a summer plateau from May to July. Revenue spikes sharply to a yearly peak of **₹422.6k in August 2026** before declining steadily through autumn to a yearly low of **₹163.9k in December 2026**. The 3-month moving average confirms a strong mid-year surge peaking around October, followed by a clear year-end slowdown.

---

## Chart 3: Order Revenue Distribution (Histogram + KDE with Mean, Median & IQR)
![Order Revenue Distribution](outputs/charts/03_revenue_distribution.png)

**Primary Trend Summary (3 sentences):**  
Order revenue is strongly **right-skewed (skewness = 2.90)**, with most transactions clustered below **₹6.4k** inside the interquartile range (**₹1.39k – ₹6.40k**). Because **58 high-value orders exceed ₹15k** (reaching up to **₹54.82k**), the **mean revenue (₹6.44k)** is pulled more than **2.1× above the median revenue (₹2.99k)**. Therefore, the median provides a much more accurate measure of a typical order value than the arithmetic mean.
