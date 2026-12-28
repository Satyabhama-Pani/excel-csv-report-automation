import csv

total_orders = 0
total_amount = 0
category_totals = {}
with open("sample_orders.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        order_id = row["order_id"].strip()
        customer = row["customer"].strip()
        category = row["category"].strip()
        amount_text = row["amount"].strip()
        status = row["status"].strip()

        if status != "Completed":
            continue
        try:
            amount = int(amount_text)
        except ValueError:
            continue
        total_orders += 1
        total_amount += amount
        category_totals[category] = category_totals.get(category, 0) + amount
        top_category = max(category_totals, key = category_totals.get)

print(f"Total completed orders: {total_orders}")
print(f"Total amount: {total_amount}")
print(f"Category totals: {category_totals}")
print(f"Top category: {top_category} {category_totals[top_category]}")

with open("summary_report.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["report", "value"])
    writer.writerow(["Total Completed Orders", total_orders])
    writer.writerow(["Total Amount", total_amount])
    writer.writerow(["Top Category", f"{top_category} ({category_totals[top_category]})"])
    for category, total in category_totals.items():
        writer.writerow([f"{category} Total", total])