from src.parser import extract_invoice_data

invoice_1 = """
Invoice Number: INV1001
Vendor: ABC Pvt Ltd
Amount: 25000
"""

invoice_2 = """
Invoice No: INV2001
Supplier: XYZ Ltd
Grand Total: 35000
"""

invoice_3 = """
Bill Number: INV3001
Company: Tech Corp
Total Amount: 45000
"""

for invoice in [invoice_1, invoice_2, invoice_3]:

    print(extract_invoice_data(invoice))