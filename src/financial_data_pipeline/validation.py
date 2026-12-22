import csv


def validate_amount(amount):
    if amount == "":
        return "Missing invoice amount", None

    try:
        amount = int(amount)

        if amount < 0:
            return "Negative amount: review required", None

        return "Valid amount", amount

    except ValueError:
        return "Invalid numerical amount", None


seen_invoices = []
total_records = 0
valid_count = 0
flagged_count = 0
total_valid_amount = 0

with open("data/invoices_sample_errors.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total_records += 1
        invoice_id = row["invoice_id"]

        if invoice_id in seen_invoices:
            print(invoice_id, "- Duplicate invoice")
            flagged_count += 1
            continue

        seen_invoices.append(invoice_id)

        status, amount = validate_amount(row["invoice_amount"])

        print(invoice_id, "-", status)

        if amount is not None:
            valid_count += 1
            total_valid_amount += amount
        else:
            flagged_count += 1

print("\nFinancial Validation Summary")
print("Total records:", total_records)
print("Valid records:", valid_count)
print("Flagged records:", flagged_count)
print("Total valid invoice amount:", total_valid_amount)