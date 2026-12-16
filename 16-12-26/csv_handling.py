import csv
from pathlib import Path

CSV_FILE = Path(__file__).with_name("orders.csv")

with CSV_FILE.open(newline="", encoding="utf-8") as file:
    orders = csv.DictReader(file)
    total = 0.0
    order_count = 0

    for order in orders:
        total += float(order["amount"])
        order_count += 1

print(f"Orders processed: {order_count}")
print(f"Total amount: {total:.2f}")
