from src.pdf_reader import extract_pdf_text
text = extract_pdf_text("invoices/sample_invoice.pdf")
print(text)