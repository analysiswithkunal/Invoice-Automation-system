import sys
import os
import io
from io import BytesIO

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__),"..")
    )
)

import streamlit as st
from src.database import dashboard_summary
from src.database import get_all_invoices
from src.ocr import extract_text
from src.parser import extract_invoice_data
from src.validator import validate_invoice
from src.database import insert_invoice
from src.database import delete_invoice
import pandas as pd
import plotly.express as px

total_invoice, total_amount = dashboard_summary()

st.title("Invoice Automation dashborad")

col1, col2 = st.columns(2)
with col1:
    st.metric(
        "Total Invoices",
        total_invoice
    )
with col2:
    st.metric(
        "Total Amount",
        f"₹{total_amount}"
    )


st.subheader(
    "Upload Invoice"
)
uploaded_file = st.file_uploader(
    "Choose Invoice",
    type=["jpg", "png", "jpeg", "pdf"]
)
if uploaded_file:
    st.write(
        "Selected:",
        uploaded_file.name
    )
    save_path = os.path.join(
        "invoices",
        uploaded_file.name
    )
    with open(
        save_path,
        "wb"
    ) as f:
        f.write(
            uploaded_file.getbuffer()
        )
    st.success(
        "File Uploaded Successfully!"
    )
    text = extract_text(save_path)
    st.subheader("OCR output")
    st.text(text)
    invoice_data = extract_invoice_data(text)
    st.subheader("Parsed Data")
    st.text(invoice_data)
    errors = validate_invoice(invoice_data)
    if errors:
        st.error("Validation Failed")
        for error in errors:
            st.error(error)
    else:
        st.success("Validation Passed")
        pass
    insert_invoice(invoice_data)

    
    
invoices = get_all_invoices()
df = pd.DataFrame(invoices)
st.subheader("Invoice Records")
search_term = st.text_input(
    "Search Invoice number or Vendor"
)
if search_term:
    df = df[
        df["invoice_number"].str.contains(
            search_term,
            case=False,
            na=False
        )
    |
    df["vendor"].str.contains(
        search_term,
        case=False,
        na=False
    )
    ]
st.dataframe(df)


st.subheader("Delete Invoice")
invoice_ids = df["id"].tolist()
selected_delete_id = st.selectbox(
    "Select Invoice ID to Delete",
    invoice_ids,
    key="delete"
)
if st.button("Delete Invoice"):
    delete_invoice(selected_delete_id)
    st.success("Invoice Deleted Successfully")
    st.rerun()


st.subheader(
    "Total Spending by vendor"
)
vendor_summary = (
    df.groupby("vendor")["total"]
    .sum()
    .reset_index()
)
fig1 = px.bar(
    vendor_summary,
    x= "vendor",
    y= "total",
    title= "Total pending By Vendor"
)
st.plotly_chart(fig1)


st.subheader(
    "Invoice count by Vendor"
)
vendor_count = (
    df.groupby("vendor")
    .size()
    .reset_index(name="invoice_count")
)
fig2 = px.bar(
    vendor_count,
    x= "vendor",
    y= "invoice_count",
    title= "Invoice Count By Vendor"
)
st.plotly_chart(fig2)


st.subheader(
    "Monthly Invoice Trend"
)
df["invoice_date"]= pd.to_datetime(df["invoice_date"],errors="coerce")
df["months"] = (df["invoice_date"].dt.strftime("%Y-%m"))
monthly_summary = (
    df.groupby("months")
    .size()
    .reset_index(name="invoice_count")
)
fig3 = px.line(
    monthly_summary,
    x= "invoice_count",
    y= "months",
    title= "Monthly Invoice Trend"
)
st.plotly_chart(fig3)


st.subheader(
    "Invoice Status Distribution"
)
status_summary = (
    df.groupby("status")
    .size()
    .reset_index(name="count")
)
fig4 = px.pie(
    status_summary,
    names= "status",
    values= "count",
    title= "Invoice Status Distribution"
)
st.plotly_chart(fig4)


st.subheader(
    "Export Report"
)
csv_data = df.to_csv(
    index=False
)
st.download_button(
    label= "Download CSV Report",
    data=csv_data,
    file_name= "invoice_report.csv",
    mime="text/csv"
)

excel_buffer = BytesIO()
with pd.ExcelWriter(
    excel_buffer,
    engine="openpyxl"
) as writer:
    df.to_excel(
        writer,
        index=False,
        sheet_name="Invoices"
    )
excel_buffer.seek(0)
st.download_button(
    label= "Download Excel Report",
    data=excel_buffer,
    file_name= "Invoice_report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)