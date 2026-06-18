import sqlite3
conn = sqlite3.connect("database/invoices.db")
cursor = conn.cursor()
cursor.execute("PRAGMA table_info(invoices)")
for column in cursor.fetchall():
    print(column)
conn.close()