from src.validator import validate_invoice

sample_data = {
    "invoice_number": "INV1001",
    "vendor": "ABC Pvt Ltd",
    "invoice_date": "16-06-2026",
    "gst_number": "08ABCDE1234F1Z5",
    "subtotal": 25000,
    "tax": 4500,
    "total": 29500
}

errors = validate_invoice(sample_data)

if errors:
    print(errors)
else:
    print("Validation Passed")