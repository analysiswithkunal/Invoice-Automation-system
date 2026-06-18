from fastapi import FastAPI
from src.database import get_all_invoices
from src.database import get_invoice_by_id
from src.database import delete_invoice
from fastapi import UploadFile, File
import shutil
import os
from src.ocr import extract_text
from src.parser import extract_invoice_data
from src.validator import validate_invoice
from src.database import insert_invoice
from src.pdf_reader import extract_pdf_text
app = FastAPI()

@app.get("/")
def home():
    return {
        "meassage":"Invoice Automation API Running"
    }
    
@app.get("/health")
def health():
    return {
        "status":"Healthy"
    }
    
@app.get("/invoices")
def get_invoice():
    invoice = get_all_invoices()
    return invoice

@app.get("/invoice/{invoice_id}")
def get_invoice(invoice_id:int):
    invoice_by_id = get_invoice_by_id(invoice_id)
    print(invoice_by_id)
    if not invoice_by_id:
        return {
            "error":"Invoice Not Found"
        }
    return invoice_by_id

@app.delete("/invoice/{invoice_id}")
def remove_invoice(invoice_id:int):
    delete_invoice(invoice_id)
    return {
        "message":f"Invoice {invoice_id} deleted successfully!"
    }

@app.post("/upload_invoice")   
def upload_invoice(file: UploadFile = File(...)):
    file_path = f"invoices/{file.filename}"
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
    
    if file.filename.lower().endswith(".pdf"):
        text = extract_pdf_text(file_path)
    else:
        text = extract_text(file_path)

    print("\nOCR OUTPUT")
    print(text)

    # PARSER
    invoice_data = extract_invoice_data(text)

    print("\nPARSED DATA")
    print(invoice_data)
    
    errors = validate_invoice(invoice_data) # VALIDATOR
    
    if errors:
        return {
            "status":"validation failed",
            "errors":errors
        }
    
    insert_invoice(invoice_data) # DATABASE
    
    return {
        "message":f"{file.filename} uploaded successfully!"
    }

        