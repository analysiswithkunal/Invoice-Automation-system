import sqlite3
from datetime import datetime

def create_connection():
    conn = sqlite3.connect("database/invoices.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS invoices(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    invoice_number TEXT,
                    vendor TEXT,
                    invoice_date TEXT,
                    gst_number TEXT,
                    subtotal REAL,
                    tax REAL,
                    total REAL,
                    status TEXT,
                    created_at TEXT
                   )
                   """)
    
    conn.commit()
    conn.close()
    
def insert_invoice(data):

    conn = create_connection()
    cursor = conn.cursor()
    
    status = "Pending"
    created_at = datetime.now().strftime(
    "%Y-%m-%d %H:%M:%S"
    )
    cursor.execute("""
        INSERT INTO invoices(
            invoice_number,
            vendor,
            invoice_date,
            gst_number,
            subtotal,
            tax,
            total,
            status,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
    (
        data.get("invoice_number"),
        data.get("vendor"),
        data.get("invoice_date"),
        data.get("gst_number"),
        data.get("subtotal"),
        data.get("tax"),
        data.get("total"),
        status,
        created_at
    ))

    conn.commit()
    conn.close()
    print("Invoice Saved Successfully!")
    
def get_all_invoices():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM invoices")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def invoice_exists(invoice_number):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT * 
                    FROM invoices
                    WHERE invoice_number = ?
                    """,(invoice_number,)
    )
    result = cursor.fetchone()
    conn.close()
    return result is not None  

  
def get_invoice_by_id(invoice_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM invoices WHERE id = ?",
        (invoice_id,)
    )
    invoice = cursor.fetchone()
    conn.close()
    if invoice:
        return dict(invoice)
    return None

def delete_invoice(invoice_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE from invoices WHERE id = ?",
        (invoice_id,)
    )
    conn.commit()
    conn.close()
    
def dashboard_summary():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM invoices")
    total_invoice = cursor.fetchone()[0]

    cursor.execute("SELECT SUM(total) FROM invoices")
    total_amount = cursor.fetchone()[0]

    conn.close()

    if total_amount is None:
        total_amount = 0

    return total_invoice, total_amount