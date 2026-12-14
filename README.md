# InvoiceGuard AI – Intelligent Invoice Verification System

An invoice processing and verification web application built with Python and Flask. InvoiceGuard AI extracts invoice information from PDF documents, validates essential fields, verifies line-item totals, and detects duplicate invoices using SQLite.

## Project Overview

InvoiceGuard AI helps simplify invoice verification by extracting important invoice details and identifying potential errors before approval.

The application provides a human-review workflow for invoices with missing information, inconsistent totals, or duplicate records.

**Important:** The application does not automatically approve or pay invoices. Human verification is required before approval.

## Key Features

- **PDF Data Extraction:** Extract vendor names, invoice numbers, invoice dates, and total amounts from text-based PDF invoices.
- **Line-Item Extraction:** Extract item descriptions, quantities, unit prices, and line totals.
- **Invoice Validation:** Identify missing or invalid invoice information.
- **Total Verification:** Compare the invoice total with the calculated line-item total.
- **Duplicate Detection:** Identify previously saved invoices using vendor name and invoice number.
- **Human Review:** Flag invoices that require manual verification.
- **Document Validation:** Reject documents that do not appear to be invoices.
- **File Upload:** Accept PDF, PNG, JPG, and JPEG file selections, with a maximum upload size of 10 MB. Currently, invoice extraction is supported for text-based PDFs only.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML, CSS |
| Database | SQLite |
| PDF Extraction | pdfplumber |
| Image Processing | Pillow |
| OCR Library | pytesseract (native Tesseract OCR not configured) |
| Testing | pytest |
| PDF Test Generation | ReportLab |
| Version Control | Git and GitHub |

## Project Structure

```text
InvoiceGuard-AI/
│
├── app.py
├── requirements.txt
├── create_test_invoices.py
├── .gitignore
│
├── services/
│   ├── __init__.py
│   ├── invoice_extractor.py
│   ├── validation.py
│   ├── duplicate_checker.py
│   └── database.py
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   └── style.css
│
├── uploads/
│
├── tests/
│   └── test_validation.py
│
├── test_invoices/
│   ├── 01_valid_invoice.pdf
│   ├── 02_missing_number.pdf
│   ├── 03_total_mismatch.pdf
│   ├── 04_duplicate_invoice.pdf
│   └── 05_non_invoice.pdf
│
└── documentation/
    ├── QUESTIONS_AND_ASSUMPTIONS.md
    └── VERIFICATION_LOG.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd InvoiceGuard-AI
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

### 2. Create a virtual environment

Windows:

```powershell
py -m venv venv
```

### 3. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
py -m pip install -r requirements.txt
```

### 5. Run the application

```powershell
py app.py
```
##  Live Demo

**Try InvoiceGuard AI:**  
https://invoiceguard-ai-3.onrender.com/

Upload an invoice and explore invoice data extraction, validation, and duplicate detection

## How It Works

1. Upload an invoice PDF.
2. Extract readable text from the PDF.
3. Identify invoice details and line items using rule-based patterns.
4. Validate required invoice fields.
5. Calculate the total of extracted line items.
6. Compare the calculated amount with the invoice total.
7. Check whether the vendor and invoice number combination already exists.
8. Display the extraction results and flag any issues for human review.

## Testing

Run the automated tests:

```bash
py -m pytest -v
```

### Manual Verification Results

| Test Case | Description | Result |
|---|---|---|
| TC-01 | Valid invoice extraction | PASS |
| TC-02 | Duplicate invoice detection | PASS |
| TC-03 | Missing invoice number | PASS |
| TC-04 | Invoice total mismatch | PASS |
| TC-05 | Non-invoice document rejection | PASS |

**Test Summary:** 5 manual test cases passed.

See `documentation/VERIFICATION_LOG.md` for detailed results.

## Current Limitations

- Text-based PDF extraction is currently supported.
- Scanned PDF and image OCR are not yet implemented.
- AI/LLM-based extraction is not yet implemented.
- Rule-based extraction may not work for every invoice layout.
- Vendor identification currently uses the first non-empty PDF text line.
- Human verification is required before invoice approval.
- SQLite is currently used for local development.

## Future Enhancements

- Integrate Tesseract OCR for scanned invoices.
- Add LLM-powered invoice data extraction.
- Support multiple invoice formats and layouts.
- Improve vendor identification and validation.
- Add a review dashboard and invoice history.
- Improve database and production deployment support.
- Add secure file-retention and deletion controls.

## Documentation

- `documentation/QUESTIONS_AND_ASSUMPTIONS.md` – Project assumptions and design decisions.
- `documentation/VERIFICATION_LOG.md` – Manual test cases and verification results.

## Author

**Sai Kiran Gandham**

B.Tech – Computer Science and Engineering (AI & ML), 2026

GitHub: https://github.com/SaiKiranGandham

LinkedIn: https://linkedin.com/in/sai-kiran-gandham-84a0b3248

---

**InvoiceGuard AI – Extract. Validate. Verify.**

Human review required before invoice approval.