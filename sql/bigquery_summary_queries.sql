-- ============================================================================
-- Assignment 3: Create a Simple Data Analysis Report
-- Google BigQuery Standard SQL Synthesis Queries
-- Source table: `project_id.analytics.sales_records_cleaned`
-- (Mirrors the verified local dataset: data/sales_records_cleaned.csv)
-- ============================================================================

-- 1. Executive KPI Summary (Total Revenue, Orders, Mean, Median, Peak Month)
WITH kpis AS (
  SELECT
    COUNT(*) AS total_orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(AVG(revenue), 2) AS mean_order_revenue,
    ROUND(MIN(revenue), 2) AS min_order_revenue,
    ROUND(MAX(revenue), 2) AS max_order_revenue,
    ROUND(PERCENTILE_CONT(revenue, 0.5) OVER (), 2) AS median_order_revenue,
    ROUND(PERCENTILE_CONT(revenue, 0.25) OVER (), 2) AS q1_revenue,
    ROUND(PERCENTILE_CONT(revenue, 0.75) OVER (), 2) AS q3_revenue
  FROM `project_id.analytics.sales_records_cleaned`
  QUALIFY ROW_NUMBER() OVER () = 1
)
SELECT * FROM kpis;

-- 2. Category & Region Revenue Contribution (supports Chart 1)
SELECT
  product_category,
  region,
  COUNT(*) AS order_count,
  ROUND(SUM(revenue), 2) AS category_region_revenue,
  ROUND(
    100.0 * SUM(revenue) / SUM(SUM(revenue)) OVER (),
    2
  ) AS pct_of_total_revenue
FROM `project_id.analytics.sales_records_cleaned`
GROUP BY product_category, region
ORDER BY category_region_revenue DESC;

-- 3. Monthly Revenue Trend with 3-Month Moving Average (supports Chart 2)
WITH monthly_rev AS (
  SELECT
    FORMAT_DATE('%Y-%m', DATE(order_date)) AS order_month,
    COUNT(*) AS order_count,
    ROUND(SUM(revenue), 2) AS monthly_revenue
  FROM `project_id.analytics.sales_records_cleaned`
  GROUP BY order_month
)
SELECT
  order_month,
  order_count,
  monthly_revenue,
  ROUND(
    AVG(monthly_revenue) OVER (
      ORDER BY order_month
      ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ),
    2
  ) AS moving_avg_3m,
  ROUND(
    100.0 * (monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY order_month))
    / NULLIF(LAG(monthly_revenue) OVER (ORDER BY order_month), 0),
    1
  ) AS mom_growth_pct
FROM monthly_rev
ORDER BY order_month;

-- 4. High-Value Segment & Skewness Driver Check (Orders > ₹15,000)
SELECT
  product_category,
  COUNTIF(revenue > 15000) AS high_value_orders,
  ROUND(SUM(IF(revenue > 15000, revenue, 0)), 2) AS high_value_revenue,
  ROUND(
    100.0 * SUM(IF(revenue > 15000, revenue, 0)) / NULLIF(SUM(revenue), 0),
    1
  ) AS high_value_share_pct
FROM `project_id.analytics.sales_records_cleaned`
GROUP BY product_category
ORDER BY high_value_revenue DESC;
