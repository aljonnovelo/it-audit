import csv
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from controls.logical_access import list_missing_field
from frontend.contents import CONTROL_OBJECTIVE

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
doc = SimpleDocTemplate(
    "report.pdf", 
    pagesize = landscape(A4), 
    leftMargin = 15 * mm, 
    rightMargin =15 * mm, 
    topMargin=15 * mm, 
    bottomMargin=15 * mm
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'SectionTitle',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=16,
    leading=20,                      # line height, about 1.2x fontSize
    textColor=colors.HexColor("#2C3E50"),
    alignment=TA_LEFT,
    spaceBefore=12,
    spaceAfter=6,
)

desc_style = ParagraphStyle(
    'SectionDesc',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=10,
    leading=14,
    textColor=colors.HexColor("#34495E"),
    alignment=TA_LEFT,         
    spaceAfter=12,
)

header_style = ParagraphStyle(
    'Header', 
    parent=styles['Normal'], 
    fontName='Helvetica-Bold', 
    fontSize=12,
    textColor=colors.whitesmoke,
    leading=14)

cell_style = ParagraphStyle(
    'Cell', 
    parent=styles['Normal'], 
    fontName='Helvetica', 
    fontSize=10, 
    leading=12)

access_title = Paragraph(CONTROL_OBJECTIVE['LOGICAL_ACCESS']['title'], title_style)
access_desc = Paragraph(CONTROL_OBJECTIVE['LOGICAL_ACCESS']['desc'], desc_style)

control_1 = CONTROL_OBJECTIVE['LOGICAL_ACCESS']['CONTROL_1']
data = [
    [Paragraph(str(h), header_style) for h in CONTROL_OBJECTIVE['HEADERS']],
    [
        Paragraph(str(control_1['id']), cell_style),
        Paragraph(str(control_1['activity']), cell_style),
        Paragraph(str(control_1['tests']), cell_style),
        Paragraph(str(list_missing_field(logs)['count']), cell_style),
    ],
]

col_widths = [doc.width * f for f in (0.10, 0.30, 0.40, 0.20)]
table = Table(
    data, 
    col_widths, 
    repeatRows=1, 
    splitInRow=1
)

style = TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2C3E50")),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
    ("TOPPADDING", (0, 0), (-1, 0), 10),
    ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#ECF0F1")),
    ("GRID", (0, 0), (-1, -1), 1, colors.black),
])
table.setStyle(style)

elements = [access_title, access_desc, table]
doc.build(elements)