class Invoice:
    def __init__(self, invoice_id, client, amount):
        self.invoice_id = invoice_id
        self.client = client
        self.amount = amount
        self.paid_amount = 0

    def receive_payment(self, payment):
        if payment <= 0:
            print("Invalid payment amount")
        elif payment > self.outstanding_balance():
            print("Payment exceeds outstanding balance")
        else:
            self.paid_amount += payment
            print("Payment recorded successfully")

    def outstanding_balance(self):
        return self.amount - self.paid_amount

    # Determine payment status
    def payment_status(self):
        if self.paid_amount == 0:
            return "Unpaid"
        elif self.outstanding_balance() == 0:
            return "Paid"
        else:
            return "Partially Paid"


invoice1 = Invoice("INV001", "ABC Technologies", 150000)

invoice1.receive_payment(50000)
invoice1.receive_payment(-10000)
invoice1.receive_payment(120000)

print("Invoice ID:", invoice1.invoice_id)
print("Client:", invoice1.client)
print("Invoice amount:", invoice1.amount)
print("Amount paid:", invoice1.paid_amount)
print("Outstanding balance:", invoice1.outstanding_balance())
print("Payment status:", invoice1.payment_status())

invoice2 = Invoice("INV002", "Orion Solutions", 85000)
invoice3 = Invoice("INV003", "Vertex Consulting", 120000)

invoice2.receive_payment(85000)

invoices = [invoice1, invoice2, invoice3]

print("\nInvoice Payment Summary")

for invoice in invoices:
    print(
        invoice.invoice_id,
        invoice.client,
        invoice.outstanding_balance(),
        invoice.payment_status()
    )
    
    total_invoiced = 0
total_paid = 0
total_outstanding = 0

for invoice in invoices:
    total_invoiced += invoice.amount
    total_paid += invoice.paid_amount
    total_outstanding += invoice.outstanding_balance()

print("\nFinancial Summary")
print(f"Total invoiced: INR {total_invoiced:,}")
print(f"Total paid: INR {total_paid:,}")
print(f"Total outstanding: INR {total_outstanding:,}")