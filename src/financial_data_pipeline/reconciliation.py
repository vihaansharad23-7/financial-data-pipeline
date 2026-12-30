import sqlite3

connection = sqlite3.connect("data/finance.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT
        i.invoice_id,
        i.client_name,
        i.invoice_amount,
        COALESCE(SUM(p.payment_amount), 0) AS total_paid,
        i.invoice_amount - COALESCE(SUM(p.payment_amount), 0)
            AS outstanding_balance
    FROM invoices AS i
    LEFT JOIN payments AS p
        ON i.invoice_id = p.invoice_id
    GROUP BY
        i.invoice_id,
        i.client_name,
        i.invoice_amount
    ORDER BY i.invoice_id
""")

results = cursor.fetchall()

print("Invoice Reconciliation Summary")

for invoice_id, client, amount, paid, outstanding in results:

    if outstanding < 0:
        status = "Overpaid - Review Required"
    elif paid == 0:
        status = "Unpaid"
    elif outstanding == 0:
        status = "Paid"
    else:
        status = "Partially Paid"

    print(
        f"{invoice_id} | {client} | "
        f"Invoiced: {amount:,} | "
        f"Paid: {paid:,} | "
        f"Outstanding: {outstanding:,} | "
        f"Status: {status}"
    )

# Calculate overall financial totals

total_invoiced = 0
total_paid = 0
total_outstanding = 0

for invoice_id, client, amount, paid, outstanding in results:
    total_invoiced += amount
    total_paid += paid
    total_outstanding += outstanding

# Calculate collection rate

collection_rate = 0

if total_invoiced > 0:
    collection_rate = (total_paid / total_invoiced) * 100

print("\nOverall Financial Summary")
print(f"Total invoiced: INR {total_invoiced:,}")
print(f"Total paid: INR {total_paid:,}")
print(f"Total outstanding: INR {total_outstanding:,}")
print(f"Collection rate: {collection_rate:.2f}%")

connection.close()