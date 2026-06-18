from parser import extract_invoice_data
text = """
Invoice Number: INV1001
Vendor: ABC Pvt Ltd
Invoice Date: 16-06-2026
GSTIN: 08ABCDE1234F1Z5
Subtotal: 25000
Tax: 4500
Total: 29500
"""
result = extract_invoice_data(text)
print(result)