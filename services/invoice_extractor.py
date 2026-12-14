
import re
import pdfplumber
from pathlib import Path


def extract_text(file_path):
    """Extract readable text from a PDF invoice."""

    path = Path(file_path)

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported currently.")

    extracted_text = []

    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                extracted_text.append(page_text)

    return "\n".join(extracted_text)


def validate_invoice_document(text):
    """Check whether the document appears to be an invoice."""

    invoice_keywords = [
        "invoice",
        "tax invoice",
        "bill to",
        "invoice number",
        "invoice no",
        "subtotal",
        "grand total",
        "total amount",
        "amount due",
        "gstin",
        "payment due"
    ]

    text_lower = text.lower()

    matches = [
        keyword for keyword in invoice_keywords
        if keyword in text_lower
    ]

    return len(matches) >= 2, matches


def extract_line_items(text):
    """Extract simple invoice line items using pattern matching."""

    line_items = []

    for line in text.splitlines():

        line = line.strip()

        # Match lines containing description, quantity, unit price and total
        pattern = (
            r"^(.+?)\s+"
            r"(\d+(?:\.\d+)?)\s+"
            r"(?:INR|Rs\.?|₹)?\s*([\d,]+(?:\.\d{1,2})?)\s+"
            r"(?:INR|Rs\.?|₹)?\s*([\d,]+(?:\.\d{1,2})?)$"
        )

        match = re.match(pattern, line, re.IGNORECASE)

        if match:
            description = match.group(1)
            quantity = float(match.group(2))
            unit_price = float(match.group(3).replace(",", ""))
            line_total = float(match.group(4).replace(",", ""))

            line_items.append({
                "description": description,
                "quantity": quantity,
                "unit_price": unit_price,
                "line_total": line_total
            })

    return line_items


def extract_invoice_data(text):
    """Extract invoice information."""

    patterns = {
        "invoice_number": [
            r"Invoice\s*(?:Number|No\.?|#)\s*[:\-]?\s*([A-Z0-9\-\/]+)",
            r"Bill\s*(?:Number|No\.?)\s*[:\-]?\s*([A-Z0-9\-\/]+)"
        ],
        "invoice_date": [
            r"Invoice\s*Date\s*[:\-]?\s*([0-9]{1,2}[\/\-][0-9]{1,2}[\/\-][0-9]{2,4})",
            r"Date\s*[:\-]?\s*([0-9]{1,2}[\/\-][0-9]{1,2}[\/\-][0-9]{2,4})"
        ],
        "total_amount": [
            r"(?:Grand\s*Total|Total\s*Amount|Invoice\s*Total|Total)\s*[:\-]?\s*(?:INR|Rs\.?|₹)?\s*([0-9,]+(?:\.[0-9]{1,2})?)"
        ]
    }

    result = {
        "invoice_number": None,
        "invoice_date": None,
        "total_amount": None,
        "vendor_name": None,
        "line_items": [],
        "raw_text": text
    }

    lines = [line.strip() for line in text.splitlines() if line.strip()]

    if lines:
        result["vendor_name"] = lines[0]

    for field, regex_list in patterns.items():

        for pattern in regex_list:

            match = re.search(pattern, text, re.IGNORECASE)

            if match:
                result[field] = match.group(1)
                break

    result["line_items"] = extract_line_items(text)

    return result


def process_invoice(file_path):
    """Validate and extract invoice information."""

    text = extract_text(file_path)

    if not text.strip():
        raise ValueError(
            "No readable text found. OCR is required for scanned PDFs."
        )

    is_invoice, matched_keywords = validate_invoice_document(text)

    if not is_invoice:
        raise ValueError(
            "This document does not appear to be an invoice. Human review required."
        )

    invoice_data = extract_invoice_data(text)
    invoice_data["matched_keywords"] = matched_keywords

    return invoice_data

