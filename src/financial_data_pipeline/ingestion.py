import csv

total_amount = 0

with open("data/invoices.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)
        amount = int(row["invoice_amount"])
        total_amount = total_amount + amount

print("Total invoice amount:", total_amount)