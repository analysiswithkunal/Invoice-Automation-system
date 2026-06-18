from pydantic import BaseModel
class InvoiceResponse(BaseModel):
    id:int
    invoice_number:str
    vendor:str
    invoice_date:str
    gst_number:str
    subtotal:float
    tax:float
    total:float
    status:str
    created_at:str