from ocr import extract_text
from parser import extract_invoice_data
from validator import validate_invoice
from database import (
    create_table,
    insert_invoice
)
create_table()


image_path = ""
text = extract_text(image_path)  # step:1 ocr
print("\nOCR OUTOUT\n")
print(text)


invoice_data = extract_invoice_data(text) # step:2 parser
print("\nPARSED DATA\n")
print(invoice_data)


errors = validate_invoice(invoice_data)  # step:3 validator
print("\nVALIDATION RESULT\n")
if errors:
    print("Validation Failed!")
    
    for error in errors:
        print(errors)
else:
    print("Validation Passed!") 
    insert_invoice(invoice_data)
    print("Invoice Saved Successfully")