from src.database import invoice_exists

invoice_number = "INV1001"

if invoice_exists(invoice_number):
    print("Duplicate Invoice  Found!")
else:
    print("Invoice Not Found")