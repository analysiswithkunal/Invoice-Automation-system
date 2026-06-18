import re 

def extract_invoice_data(text):
    data = {}
    invoice_patterns = [
    r"Invoice Number\s*:\s*(\S+)",
    r"Invoice No\s*:\s*(\S+)",
    r"Invoice #\s*:\s*(\S+)",
    r"Bill Number\s*:\s*(\S+)"]
    for pattern in invoice_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data["invoice_number"] = match.group(1)
            break
    
    vendor_patterns = [
    r"Vendor\s*:\s*(.+)",
    r"Supplier\s*:\s*(.+)",
    r"Company\s*:\s*(.+)",
    r"Sold By\s*:\s*(.+)"]
    for pattern in vendor_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data["vendor"] = match.group(1).strip()
            break
    
    gst_patterns = [
    r"GST\s*:\s*([A-Z0-9]+)",
    r"GSTIN\s*:\s*([A-Z0-9]+)",
    r"GST Number\s*:\s*([A-Z0-9]+)",
    r"GST No\s*:\s*([A-Z0-9]+)"]
    for pattern in gst_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data["gst_number"] = match.group(1)
            break
        
    date_pattern = [
    r"Date\s*:\s*(\d{2}-\d{2}-\d{4})",
    r"Invoice Date\s*:\s*(\d{2}-\d{2}-\d{4})"]
    for pattern in date_pattern:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data["invoice_date"] = match.group(1)
            break
        
    subtotal_pattern = [
    r"Subtotal\s*:\s*(\d+)",
    r"subtotal\s*:\s*(\d+)",
    r"Amount\s*:\s*(\d+)"]
    for pattern in subtotal_pattern:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data["subtotal"] = float(match.group(1))
            break
        
    tax_patterns = [
    r"Tax\s*:\s*(\d+)",
    r"tax\s*:\s*(\d+)",
    r"GST Amount\s*:\s*(\d+)"]
    for pattern in tax_patterns :
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data["tax"] = float(match.group(1))
            break
        
    total_patterns = [
    r"\bTotal\s*:\s*(\d+)",
    r"\bGrand Total\s*:\s*(\d+)",
    r"\bTotal Amount\s*:\s*(\d+)",
    r"\btotal\s*:\s*(\d+)"]
    for pattern in total_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data["total"] = float(match.group(1))
            break
    
    return data