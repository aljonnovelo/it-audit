import csv
import streamlit as st
from frontend.create_pdf import create_pdf

# Upload data
uploaded_file = st.file_uploader("Choose a file")

# Process uploaded file
if uploaded_file is not None:
    # Read authentication logs
    reader = csv.reader(
        uploaded_file.getvalue().decode("utf-8").splitlines()
    )
    header = next(reader)  # skip the header row
    logs = []
    for row in reader:
        logs.append(row)

    # Create pdf
    create_pdf(logs)

    # Show pdf
    st.pdf("report.pdf", height=500, alt="SOC 1 Report",)
    with open("report.pdf", "rb") as pdf_file:
        pdf_bytes = pdf_file.read()

    # Allow pdf download
    st.download_button(
        label="Download Report",
        data=pdf_bytes,
        file_name="SOC 1 Report",
        mime="application/pdf"
    )