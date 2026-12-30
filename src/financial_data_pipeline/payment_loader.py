import csv
import sqlite3

connection = sqlite3.connect("data/finance.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

payments = []

try:
    with open("data/payments.csv", "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            payments.append((
                row["payment_id"],
                row["invoice_id"],
                row["payment_date"],
                int(row["payment_amount"])
            ))

    cursor.executemany("""
        INSERT INTO payments (
            payment_id,
            invoice_id,
            payment_date,
            payment_amount
        )
        VALUES (?, ?, ?, ?)
        ON CONFLICT(payment_id) DO NOTHING
    """, payments)

    inserted_count = cursor.rowcount
    skipped_count = len(payments) - inserted_count

    connection.commit()

    print("Payment loading completed")
    print("Records processed:", len(payments))
    print("Records inserted:", inserted_count)
    print("Records skipped:", skipped_count)

except (sqlite3.Error, ValueError, KeyError, OSError) as error:
    connection.rollback()
    print("Payment loading error:", error)
    raise

finally:
    connection.close()