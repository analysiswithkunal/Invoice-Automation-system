from database import get_all_invoices

rows = get_all_invoices()

for row in rows:
    print(row)