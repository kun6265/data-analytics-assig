-- ============================================================================
-- Assignment 1: Load and Explore a Dataset
-- Advanced SQL Exploration Script (SQLite / Standard ANSI SQL compatible)
-- Table: sales_records
-- ============================================================================

-- 1. Dataset Overview: Total row count and distinct order count
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS distinct_orders,
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_order_rows
FROM sales_records;

-- 2. Schema Inspection: Column names and inferred data types
PRAGMA table_info(sales_records);

-- 3. Sample Preview: First 5 rows
SELECT *
FROM sales_records
LIMIT 5;

-- 4. Missing Value (NULL / Empty) Audit per key column
SELECT
    SUM(CASE WHEN order_id IS NULL OR order_id = '' THEN 1 ELSE 0 END) AS null_order_id,
    SUM(CASE WHEN order_date IS NULL OR order_date = '' THEN 1 ELSE 0 END) AS null_order_date,
    SUM(CASE WHEN customer_id IS NULL OR customer_id = '' THEN 1 ELSE 0 END) AS null_customer_id,
    SUM(CASE WHEN region IS NULL OR region = '' THEN 1 ELSE 0 END) AS null_region,
    SUM(CASE WHEN product_category IS NULL OR product_category = '' THEN 1 ELSE 0 END) AS null_product_category,
    SUM(CASE WHEN quantity IS NULL THEN 1 ELSE 0 END) AS null_quantity,
    SUM(CASE WHEN unit_price IS NULL THEN 1 ELSE 0 END) AS null_unit_price,
    SUM(CASE WHEN discount_pct IS NULL THEN 1 ELSE 0 END) AS null_discount_pct,
    SUM(CASE WHEN revenue IS NULL THEN 1 ELSE 0 END) AS null_revenue,
    SUM(CASE WHEN rating IS NULL THEN 1 ELSE 0 END) AS null_rating
FROM sales_records;

-- 5. Exact Duplicate Order Detection
SELECT
    order_id,
    order_date,
    customer_id,
    product_name,
    quantity,
    revenue,
    COUNT(*) AS occurrence_count
FROM sales_records
GROUP BY order_id, order_date, customer_id, product_name, quantity, revenue
HAVING COUNT(*) > 1
ORDER BY order_id;

-- 6. Advanced SQL: Descriptive Summary Statistics (Mean, Median, Min, Max)
-- Uses CTEs + Window Functions (ROW_NUMBER and COUNT OVER) to compute exact Median.
WITH unpivoted_metrics AS (
    SELECT 'quantity' AS metric, CAST(quantity AS REAL) AS val FROM sales_records WHERE quantity IS NOT NULL
    UNION ALL
    SELECT 'unit_price' AS metric, CAST(unit_price AS REAL) AS val FROM sales_records WHERE unit_price IS NOT NULL
    UNION ALL
    SELECT 'discount_pct' AS metric, CAST(discount_pct AS REAL) AS val FROM sales_records WHERE discount_pct IS NOT NULL
    UNION ALL
    SELECT 'revenue' AS metric, CAST(revenue AS REAL) AS val FROM sales_records WHERE revenue IS NOT NULL
    UNION ALL
    SELECT 'rating' AS metric, CAST(rating AS REAL) AS val FROM sales_records WHERE rating IS NOT NULL
),
ranked AS (
    SELECT
        metric,
        val,
        ROW_NUMBER() OVER (PARTITION BY metric ORDER BY val) AS rn,
        COUNT(*) OVER (PARTITION BY metric) AS cnt
    FROM unpivoted_metrics
),
medians AS (
    SELECT
        metric,
        ROUND(AVG(val), 2) AS median_val
    FROM ranked
    WHERE rn IN (
        CAST((cnt + 1) / 2 AS INT),
        CAST((cnt + 2) / 2 AS INT)
    )
    GROUP BY metric
)
SELECT
    u.metric AS column_name,
    COUNT(*) AS non_null_count,
    ROUND(AVG(u.val), 2) AS mean_val,
    m.median_val,
    ROUND(MIN(u.val), 2) AS min_val,
    ROUND(MAX(u.val), 2) AS max_val
FROM unpivoted_metrics u
JOIN medians m ON u.metric = m.metric
GROUP BY u.metric, m.median_val
ORDER BY
    CASE u.metric
        WHEN 'quantity' THEN 1
        WHEN 'unit_price' THEN 2
        WHEN 'discount_pct' THEN 3
        WHEN 'revenue' THEN 4
        WHEN 'rating' THEN 5
    END;

-- 7. Data Quality Check: Inconsistent Region Casing
SELECT
    region,
    UPPER(region) AS normalized_region,
    COUNT(*) AS row_count
FROM sales_records
GROUP BY region
ORDER BY normalized_region, region;

-- 8. Revenue Breakdown by Product Category (Normalized)
SELECT
    product_category,
    COUNT(*) AS order_count,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(AVG(revenue), 2) AS avg_order_value,
    ROUND(MIN(revenue), 2) AS min_revenue,
    ROUND(MAX(revenue), 2) AS max_revenue
FROM sales_records
GROUP BY product_category
ORDER BY total_revenue DESC;
