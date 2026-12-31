import csv, random
from datetime import datetime, timedelta

SEED = 1040998                      # last digits of the register number
ROWS = 100_000
random.seed(SEED)

CATALOGUE = {
    "Electronics": [("Laptop", 45000), ("Mobile", 18000), ("Headphones", 1500),
                    ("Television", 32000), ("Keyboard", 1200)],
    "Grocery":     [("Rice", 650), ("Milk", 60), ("Bread", 45),
                    ("Sugar", 55), ("Cooking Oil", 150)],
    "Clothing":    [("Shirt", 900), ("Jeans", 1500), ("Shoes", 2200), ("T-Shirt", 600)],
    "Furniture":   [("Chair", 2500), ("Table", 5000), ("Sofa", 22000)],
    "Appliances":  [("Mixer", 3500), ("Fan", 2000), ("Refrigerator", 28000)],
}
items = [(n, c, p) for c, lst in CATALOGUE.items() for n, p in lst]
week_start = datetime(2026, 12, 14)

with open("sales_week.csv", "w", newline="", encoding="utf-8") as f:
    out = csv.writer(f)
    out.writerow(["bill_no", "store_code", "item", "category", "qty", "rate", "sold_at"])
    for n in range(1, ROWS + 1):
        item, cat, rate = random.choice(items)
        when = week_start + timedelta(seconds=random.randrange(7 * 86400))
        out.writerow([f"BILL{n:06d}", f"ST{random.randint(1, 200):03d}", item, cat,
                      random.randint(1, 5), rate, when.strftime("%Y-%m-%d %H:%M:%S")])
print(ROWS, "records written to sales_week.csv")
