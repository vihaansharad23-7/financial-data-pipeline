import csv

client_totals = {}

with open("data/invoices.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        client = row["client_name"]
        amount = int(row["invoice_amount"])

        client_totals[client] = client_totals.get(client, 0) + amount

ranked_clients = sorted(
    client_totals.items(),
    key=lambda item: item[1],
    reverse=True
)

print("\nClient Invoice Summary")

for rank, (client, amount) in enumerate(ranked_clients, start=1):
    print(f"{rank}. {client}: INR {amount:,}")

print(f"\nTotal clients: {len(client_totals)}")
print(f"Total invoiced amount: INR {sum(client_totals.values()):,}")