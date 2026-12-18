"""Generates made-up sales data (sample data) for the before/after comparison.
Deterministic (fixed seed), so that before and after show the same numbers."""
import csv, random

random.seed(2026)
REGIONS = {"North": 1.00, "South": 1.25, "West": 1.10, "East": 0.70}
GROUPS = {"Furniture": 42000, "Lighting": 18000, "Textiles": 15000, "Kitchen": 26000, "Decor": 9000}
SEASON = [0.82, 0.78, 0.92, 0.98, 1.00, 0.95, 0.90, 0.93, 1.02, 1.08, 1.22, 1.40]
PRICE = {"Furniture": 420, "Lighting": 85, "Textiles": 45, "Kitchen": 160, "Decor": 25}
GROWTH = {"North": 1.06, "South": 1.09, "West": 1.02, "East": 0.96}

rows = []
for year in (2025, 2026):
    for m in range(1, 13):
        if year == 2026 and m == 12:
            break  # data as of end of November 2026
        for region, rf in REGIONS.items():
            for group, base in GROUPS.items():
                trend = GROWTH[region] if year == 2026 else 1.0
                revenue = base * rf * SEASON[m - 1] * trend * random.uniform(0.88, 1.12)
                plan = base * rf * SEASON[m - 1] * (1.05 if year == 2026 else 1.0)
                rows.append({
                    "month": f"{year}-{m:02d}", "region": region, "product_group": group,
                    "revenue_eur": round(revenue, 2), "plan_eur": round(plan, 2),
                    "units": round(revenue / PRICE[group] * random.uniform(0.95, 1.05)),
                })

with open("sales-sample-data.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
print(len(rows), "rows")
