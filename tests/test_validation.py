
from services.validation import validate_invoice


def test_valid_invoice():
    invoice = {
        "vendor_name": "ABC Technologies",
        "invoice_number": "INV-1001",
        "invoice_date": "14/12/2026",
        "total_amount": "1500.00",
        "line_items": [
            {"description": "Keyboard", "quantity": 1,
             "unit_price": 1000, "line_total": 1000},
            {"description": "Mouse", "quantity": 1,
             "unit_price": 500, "line_total": 500}
        ]
    }

    result = validate_invoice(invoice)

    assert result["is_valid"] is True
    assert result["calculated_total"] == 1500.00
    assert result["difference"] == 0


def test_missing_invoice_number():
    invoice = {
        "vendor_name": "ABC Technologies",
        "invoice_number": None,
        "invoice_date": "14/12/2026",
        "total_amount": "1500",
        "line_items": []
    }

    result = validate_invoice(invoice)

    assert result["is_valid"] is False
    assert "Invoice number is missing." in result["errors"]


def test_total_mismatch():
    invoice = {
        "vendor_name": "ABC Technologies",
        "invoice_number": "INV-1002",
        "invoice_date": "14/12/2026",
        "total_amount": "2000",
        "line_items": [
            {"description": "Keyboard", "quantity": 1,
             "unit_price": 1000, "line_total": 1000}
        ]
    }

    result = validate_invoice(invoice)

    assert result["is_valid"] is False
    assert result["difference"] == 1000
    assert len(result["warnings"]) > 0
