import csv
from pathlib import Path

DATA = Path("data")
DATA.mkdir(exist_ok=True)

rows = [
    {"order_id": 1001, "amount": 540},
    {"order_id": 1002, "amount": 1799}
]

with open(DATA / "orders.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["order_id", "amount"])
    w.writeheader()
    w.writerows(rows)

print((DATA / "orders.csv").read_text())

with open(DATA / "orders.csv", newline="") as f:
    total = sum(float(r["amount"]) for r in csv.DictReader(f))

print("total:", total)
