# Dataset Exploration Summary Report

- **Source file:** `data/sales_records.csv`
- **Total rows:** 505 (500 distinct orders + 5 exact duplicates)
- **Total columns:** 13
- **Pandas vs SQL cross-check:** 0 mismatches

## Schema & Missing Value Inspection

| column_name | dtype | non_null_count | null_count | null_pct | unique_count |
| --- | --- | --- | --- | --- | --- |
| order_id | str | 505 | 0 | 0.0 | 500 |
| order_date | str | 505 | 0 | 0.0 | 260 |
| customer_id | str | 505 | 0 | 0.0 | 157 |
| customer_segment | str | 505 | 0 | 0.0 | 3 |
| region | str | 505 | 0 | 0.0 | 8 |
| product_category | str | 505 | 0 | 0.0 | 4 |
| product_name | str | 505 | 0 | 0.0 | 14 |
| quantity | int64 | 505 | 0 | 0.0 | 13 |
| unit_price | float64 | 505 | 0 | 0.0 | 499 |
| discount_pct | float64 | 463 | 42 | 8.32 | 5 |
| revenue | float64 | 505 | 0 | 0.0 | 500 |
| payment_method | str | 505 | 0 | 0.0 | 5 |
| rating | float64 | 427 | 78 | 15.45 | 28 |

## Descriptive Summary Statistics (Numeric Columns)

| column_name | non_null_count | mean | median | min | max | std | q1 | q3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| quantity | 505 | 4.0 | 4.0 | 1.0 | 23.0 | 2.87 | 2.0 | 5.0 |
| unit_price | 505 | 1789.74 | 864.11 | 189.21 | 9160.73 | 2317.4 | 525.49 | 1640.95 |
| discount_pct | 463 | 9.81 | 10.0 | 0.0 | 20.0 | 7.13 | 5.0 | 15.0 |
| revenue | 505 | 6394.03 | 2990.48 | 160.19 | 54818.1 | 9578.78 | 1387.14 | 6315.4 |
| rating | 427 | 4.08 | 4.1 | 1.8 | 5.0 | 0.65 | 3.6 | 4.6 |

## Revenue Breakdown by Product Category (SQL)

| product_category | order_count | total_revenue | avg_order_value | min_revenue | max_revenue |
| --- | --- | --- | --- | --- | --- |
| Furniture | 124 | 1820653.83 | 14682.69 | 1036.66 | 54818.1 |
| Electronics | 139 | 951865.48 | 6847.95 | 671.3 | 47278.51 |
| Accessories | 125 | 288149.26 | 2305.19 | 421.18 | 9337.68 |
| Office Supplies | 117 | 168317.06 | 1438.61 | 160.19 | 12094.94 |

## Exact Duplicate Orders Detected (SQL)

| order_id | order_date | customer_id | product_name | quantity | revenue | occurrence_count |
| --- | --- | --- | --- | --- | --- | --- |
| ORD-1013 | 2026-01-04 | CUST-133 | Wireless Mouse | 3 | 2348.49 | 2 |
| ORD-1048 | 2026-10-09 | CUST-223 | Standing Desk Mat | 3 | 4745.68 | 2 |
| ORD-1139 | 2026-02-21 | CUST-115 | Notebook Pack | 2 | 546.62 | 2 |
| ORD-1291 | 2026-09-07 | CUST-184 | Standing Desk Mat | 1 | 1545.7 | 2 |
| ORD-1412 | 2026-04-30 | CUST-180 | Phone Dock | 2 | 1237.89 | 2 |
