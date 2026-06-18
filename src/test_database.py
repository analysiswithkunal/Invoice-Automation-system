from database import create_table
from database import insert_invoice

create_table()

sample_data = {
    "invoice_number": "INV3001",
    "vendor": "ABC Pvt Ltd",
    "invoice_date": "16-06-2026",
    "gst_number": "28ABCDE1234F1Z5",
    "subtotal": 25000,
    "tax": 4500,
    "total": 29500,

}
insert_invoice(sample_data)
