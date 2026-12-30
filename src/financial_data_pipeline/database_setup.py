import sqlite3

connection = sqlite3.connect("data/finance.db")

cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS invoices (
        invoice_id TEXT PRIMARY KEY NOT NULL,
        client_name TEXT NOT NULL,
        invoice_date TEXT NOT NULL,
        invoice_amount INTEGER NOT NULL CHECK (invoice_amount > 0),
        currency TEXT NOT NULL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS payments (
        payment_id TEXT PRIMARY KEY NOT NULL,
        invoice_id TEXT NOT NULL,
        payment_date TEXT NOT NULL,
        payment_amount INTEGER NOT NULL CHECK (payment_amount > 0),
        FOREIGN KEY (invoice_id) REFERENCES invoices(invoice_id)
    )
""")

connection.commit()

print("Invoices table created successfully")
print("Payments table created successfully")

connection.close()