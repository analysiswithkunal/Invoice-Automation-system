import re

def validate_gst(gst):
    pattern  = r"^\d{2}[A-Z]{5}\d{4}[A-Z][A-Z0-9]Z[A-Z0-9]$"
    return bool(
        re.match(
            pattern,
            gst.upper()
        )
    )
    
def validate_invoice(data):

    errors = []

    if not data.get("invoice_number"):
        errors.append("Invoice Number Missing")

    if not data.get("vendor"):
        errors.append("Vendor Missing")

    if not data.get("invoice_date"):
        errors.append("Invoice Date Missing")

    if not data.get("gst_number"):
        errors.append("GST Number Missing")

    if data.get("subtotal") is None:
        errors.append("Subtotal Missing")

    if data.get("tax") is None:
        errors.append("Tax Missing")

    if data.get("total") is None:
        errors.append("Total Missing")
    
    gst = data.get("gst_number")    
    if gst:
        if not validate_gst(gst):
            errors.append("Invalid GST number")
            
    subtotal = data.get("subtotal")
    tax = data.get("tax")
    total = data.get("total")
    if subtotal is not None and tax is not None and total is not None:
        calculated_total = float(subtotal)+float(tax)
        if calculated_total != float(total):
            errors.append(
                f"Amount Mismatched: Expected {calculated_total}, Found {total}")

    return errors