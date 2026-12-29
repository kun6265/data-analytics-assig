# Initial Observations — Structure & Data Quality

**Dataset:** `data/sales_records.csv` (505 rows × 13 columns)  
**Assignment:** Assignment 1 — Load and Explore a Dataset  
**Prepared for:** Senior Mentor Arjun Mehta

---

## Observation 1: Missing Values Are Concentrated in Optional Fields
Out of **505 total rows**, only two columns contain missing (`NULL`) values:
- `rating`: **78 missing values (15.45%)**
- `discount_pct`: **42 missing values (8.32%)**

All core transactional and identifier fields (`order_id`, `order_date`, `customer_id`, `customer_segment`, `region`, `product_category`, `product_name`, `quantity`, `unit_price`, `revenue`, `payment_method`) are **100% populated** with zero nulls.

**Recommended next step:** Impute missing `discount_pct` values with `0.0` (only after verifying whether `revenue` reflects zero discount), and keep `rating` as `NULL` (or add a `has_rating` flag) so unrated orders do not bias average rating calculations.

---

## Observation 2: Duplicate Records and Inconsistent Casing Require Cleaning Before Aggregation
Two structural data-quality issues were caught during inspection:
- **Exact Duplicate Orders:** **5 duplicate rows** appear twice (`ORD-1013`, `ORD-1048`, `ORD-1139`, `ORD-1291`, `ORD-1412`), inflating the row count from **500 distinct orders** to **505 rows**.
- **Inconsistent `region` Casing:** Instead of 4 unique regions, the raw column contains **8 distinct values** (`East`, `North`, `South`, `West`, `east`, `north`, `south`, `west`), with **23 rows** using lowercase formatting.

**Recommended next step:** Deduplicate on exact rows (`DROP` duplicates keeping the first record) and standardize `region` with `str.title()` / `UPPER()` before performing regional rollups or dashboarding.

---

## Observation 3: Right-Skewed Revenue & Bulk-Order Outliers Pull Mean Far Above Median
Comparing central tendency metrics reveals substantial positive (right) skew in monetary fields:
- `revenue`: **Mean = 6,394.03** vs. **Median = 2,990.48** (mean is **2.14×** the median; range: 160.19 – 54,818.10; std = 9,578.78)
- `unit_price`: **Mean = 1,789.74** vs. **Median = 864.11** (mean is **2.07×** the median; range: 189.21 – 9,160.73; std = 2,317.40)

This skew is driven by two factors:
1. High-ticket **Furniture** orders generate **1,820,653.83** in total revenue (**14,682.69** average order value vs. **1,438.61** for Office Supplies).
2. **12 IQR bulk-quantity outliers** (quantities up to **23 units**, compared to a typical Q1–Q3 range of 2–5 units).

**Recommended next step:** Report **median and IQR** alongside mean when summarizing typical order values so high-value bulk transactions do not distort business KPIs.
