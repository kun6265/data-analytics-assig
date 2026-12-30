# Data Cleaning Report (Before vs. After)

- **Raw input:** `data/sales_records.csv`
- **Cleaned output:** `data/sales_records_cleaned.csv`

| Check | Before Cleaning | Action Taken | After Cleaning |
| --- | ---: | --- | ---: |
| Total rows | 505 | Removed 5 exact duplicates | 500 |
| Duplicate rows | 5 | `drop_duplicates(keep='first')` | 0 |
| Missing `discount_pct` | 42 | Filled with `0.0` + added `discount_was_missing` flag | 0 |
| Missing `rating` | 78 | Imputed median (`4.1`) + added `has_rating` flag | 0 |
| Total null cells | 120 | Handled all nulls with provenance flags | 0 |
| `region` unique values | 8 | Standardized casing (`strip().title()`), fixed 23 rows | 4 |
| Revenue formula check | — | Verified `quantity * unit_price * (1 - discount_pct/100)` | 0 mismatches |

## Date Coverage & Cleaned Revenue Totals
- **Order date range:** 2026-01-02 to 2026-12-22
- **Total revenue (deduplicated):** ₹3,218,561.25
- **Mean order revenue:** ₹6,437.12
- **Median order revenue:** ₹2,994.14
- **IQR (Q1 – Q3):** ₹1,387.15 – ₹6,395.64
