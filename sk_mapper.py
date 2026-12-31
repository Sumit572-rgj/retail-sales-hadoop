import csv
import sys
from datetime import datetime

def emit(group, name, value):
    print(f"{group}:{name}\t{value}")

for rec in csv.reader(sys.stdin):
    if len(rec) != 7 or rec[0] == "bill_no":
        continue
    bill, store, item, cat, qty, rate, sold_at = (x.strip() for x in rec)
    try:
        qty, rate = int(qty), int(rate)
        when = datetime.strptime(sold_at, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        continue
    if not all((bill, store, item, cat)) or qty <= 0 or rate <= 0:
        continue
    amount = qty * rate
    emit("store", store, amount)
    emit("units", item, qty)
    emit("category", cat, amount)
    emit("day", when.strftime("%Y-%m-%d"), amount)
    emit("slot", f"{when.hour // 4 * 4:02d}-{when.hour // 4 * 4 + 3:02d} h", amount)
    emit("all", "revenue", amount)
    emit("all", "bills", 1)
