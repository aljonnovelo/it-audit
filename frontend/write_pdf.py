import csv
from fpdf import FPDF, FPDFException
from tests.logical_access import list_missing_field

# DATA PROCESSING
# Read authentication logs
try:
    with open('sample_logs/authentication.csv', mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        header = next(reader)  # skip the header row
        logs = []
        for row in reader:
            logs.append(row)
except FileNotFoundError:
    print("Error: The file 'sample_logs/authentication.csv' was not found.")

# RESULT PROCESSING
# Write results in a pdf file
try:
    # Initialize format
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)

    # Write results
    pdf.multi_cell(0, 10, text=list_missing_field(logs))
    pdf.output("report.pdf")
except FPDFException as e:
    print(f"FPDF generation error: {e}")