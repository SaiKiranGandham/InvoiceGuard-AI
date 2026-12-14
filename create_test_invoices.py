
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from pathlib import Path

OUTPUT = Path("test_invoices")
OUTPUT.mkdir(exist_ok=True)


def create_pdf(filename, lines):
    path = OUTPUT / filename
    pdf = canvas.Canvas(str(path), pagesize=A4)

    y = 800

    for line in lines:
        pdf.drawString(60, y, line)
        y -= 30

    pdf.save()
    print(f"Created: {path}")


# 1. Valid invoice
create_pdf("01_valid_invoice.pdf", [
    "ABC Technologies",
    "TAX INVOICE",
    "Invoice Number: INV-1001",
    "Invoice Date: 14/12/2026",
    "Bill To: Customer",
    "Description Quantity Unit Price Total",
    "Keyboard 1 1000.00 1000.00",
    "Mouse 1 500.00 500.00",
    "Grand Total: INR 1500.00"
])

# 2. Missing invoice number
create_pdf("02_missing_number.pdf", [
    "XYZ Solutions",
    "TAX INVOICE",
    "Invoice Date: 14/12/2026",
    "Bill To: Customer",
    "Laptop Bag 1 800.00 800.00",
    "Grand Total: INR 800.00"
])

# 3. Incorrect invoice total
create_pdf("03_total_mismatch.pdf", [
    "Tech World",
    "TAX INVOICE",
    "Invoice Number: INV-1003",
    "Invoice Date: 14/12/2026",
    "Bill To: Customer",
    "USB Cable 2 200.00 400.00",
    "Grand Total: INR 500.00"
])

# 4. Duplicate of invoice 1
create_pdf("04_duplicate_invoice.pdf", [
    "ABC Technologies",
    "TAX INVOICE",
    "Invoice Number: INV-1001",
    "Invoice Date: 14/12/2026",
    "Bill To: Customer",
    "Keyboard 1 1000.00 1000.00",
    "Mouse 1 500.00 500.00",
    "Grand Total: INR 1500.00"
])

# 5. Non-invoice document
create_pdf("05_non_invoice.pdf", [
    "STUDENT INFORMATION",
    "Examination Admit Card",
    "Student Name: Sample Student",
    "Examination Year: 2026",
    "Subject: Computer Science"
])

print("\nAll five sample PDFs created successfully.")
