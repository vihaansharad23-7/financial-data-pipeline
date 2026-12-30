import csv
import sqlite3

connection = sqlite3.connect("data/finance.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

invoices = []

try:
    with open("data/invoices.csv", "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            invoices.append((
                row["invoice_id"],
                row["client_name"],
                row["invoice_date"],
                int(row["invoice_amount"]),
                row["currency"]
            ))

    cursor.executemany("""
        INSERT INTO invoices (
            invoice_id,
            client_name,
            invoice_date,
            invoice_amount,
            currency
        )
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(invoice_id) DO NOTHING
    """, invoices)

    inserted_count = cursor.rowcount
    skipped_count = len(invoices) - inserted_count

    connection.commit()

    print("Invoice loading completed")
    print("Records processed:", len(invoices))
    print("Records inserted:", inserted_count)
    print("Records skipped:", skipped_count)

    cursor.execute("""
        SELECT COUNT(*), COALESCE(SUM(invoice_amount), 0)
        FROM invoices
    """)

    total_records, total_amount = cursor.fetchone()

    print("\nDatabase Summary")
    print("Total invoices:", total_records)
    print(f"Total invoiced amount: INR {total_amount:,}")

except (sqlite3.Error, ValueError, KeyError, OSError) as error:
    connection.rollback()
    print("Database error:", error)
    raise

finally:
    connection.close()