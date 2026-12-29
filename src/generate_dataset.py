"""Generate a realistic sample sales CSV dataset for Assignment 1.

Produces `data/sales_records.csv` with 500 transaction rows (plus 5 intentional
duplicate rows = 505 total) and realistic data quality nuances so that initial
exploration surfaces meaningful structural and quality findings.
"""

from __future__ import annotations

import csv
import random
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_PATH = ROOT / "data" / "sales_records.csv"

REGIONS = ["North", "South", "East", "West"]
SEGMENTS = ["Consumer", "Corporate", "Small Business"]
CATEGORIES = {
    "Electronics": [("Wireless Mouse", 799.0), ("USB-C Hub", 1499.0), ("Mechanical Keyboard", 3299.0), ("Monitor Stand", 1899.0)],
    "Office Supplies": [("Notebook Pack", 299.0), ("Gel Pen Set", 199.0), ("Desk Organizer", 649.0), ("Whiteboard Markers", 349.0)],
    "Furniture": [("Ergonomic Chair", 8499.0), ("Standing Desk Mat", 1599.0), ("LED Desk Lamp", 1299.0)],
    "Accessories": [("Laptop Sleeve", 899.0), ("Cable Kit", 499.0), ("Phone Dock", 699.0)],
}
PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Net Banking", "Cash on Delivery"]


def generate_rows(seed: int = 42, n_base: int = 500) -> list[dict[str, object]]:
    rng = random.Random(seed)
    start_date = date(2026, 1, 1)
    rows: list[dict[str, object]] = []

    for i in range(1, n_base + 1):
        order_date = start_date + timedelta(days=rng.randint(0, 355))
        category = rng.choice(list(CATEGORIES.keys()))
        product_name, base_price = rng.choice(CATEGORIES[category])
        unit_price = round(base_price * rng.uniform(0.95, 1.08), 2)

        # Realistic quantity distribution with a few high-value bulk orders
        if rng.random() < 0.02:
            quantity = rng.randint(15, 25)  # bulk outlier
        else:
            quantity = rng.randint(1, 6)

        # Occasional missing discount (approx. 8%)
        discount_pct: float | str
        if rng.random() < 0.08:
            discount_pct = ""
            effective_discount = 0.0
        else:
            effective_discount = rng.choice([0, 5, 10, 15, 20])
            discount_pct = float(effective_discount)

        revenue = round(quantity * unit_price * (1 - effective_discount / 100.0), 2)

        # Occasional missing customer rating (approx. 14%)
        rating: float | str
        if rng.random() < 0.14:
            rating = ""
        else:
            rating = round(min(5.0, max(1.0, rng.gauss(4.1, 0.7))), 1)

        region = rng.choice(REGIONS)
        # Minor casing inconsistency on ~3% of rows
        if rng.random() < 0.03:
            region = region.lower()

        rows.append(
            {
                "order_id": f"ORD-{1000 + i}",
                "order_date": order_date.isoformat(),
                "customer_id": f"CUST-{rng.randint(100, 260)}",
                "customer_segment": rng.choice(SEGMENTS),
                "region": region,
                "product_category": category,
                "product_name": product_name,
                "quantity": quantity,
                "unit_price": unit_price,
                "discount_pct": discount_pct,
                "revenue": revenue,
                "payment_method": rng.choice(PAYMENT_METHODS),
                "rating": rating,
            }
        )

    # Inject 5 exact duplicate records to test duplicate detection
    for dup_idx in (12, 47, 138, 290, 411):
        rows.append(dict(rows[dup_idx]))

    return rows


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    rows = generate_rows()
    fieldnames = list(rows[0].keys())
    with OUTPUT_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows ({len(fieldnames)} columns) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
