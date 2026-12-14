
from datetime import datetime


def validate_invoice(invoice_data):
    """Validate invoice fields and compare line-item totals."""

    errors = []
    warnings = []

    vendor = invoice_data.get("vendor_name")
    invoice_number = invoice_data.get("invoice_number")
    invoice_date = invoice_data.get("invoice_date")
    total_amount = invoice_data.get("total_amount")
    line_items = invoice_data.get("line_items", [])

    # 1. Vendor validation
    if not vendor:
        errors.append("Vendor name is missing.")

    # 2. Invoice number validation
    if not invoice_number:
        errors.append("Invoice number is missing.")

    # 3. Date validation
    if not invoice_date:
        errors.append("Invoice date is missing.")
    else:
        valid_date = False

        for date_format in (
            "%d/%m/%Y", "%d-%m-%Y",
            "%m/%d/%Y", "%m-%d-%Y",
            "%d/%m/%y", "%d-%m-%y"
        ):
            try:
                datetime.strptime(invoice_date, date_format)
                valid_date = True
                break
            except ValueError:
                continue

        if not valid_date:
            errors.append("Invoice date format is invalid.")

    # 4. Total amount validation
    invoice_total = None

    if not total_amount:
        errors.append("Total amount is missing.")
    else:
        try:
            invoice_total = float(
                str(total_amount).replace(",", "").replace("₹", "").replace("Rs.", "").strip()
            )

            if invoice_total <= 0:
                errors.append("Total amount must be greater than zero.")

        except ValueError:
            errors.append("Total amount is invalid.")

    # 5. Line-item total calculation
    calculated_total = sum(
        float(item.get("line_total", 0))
        for item in line_items
    )

    difference = None

    if not line_items:
        warnings.append(
            "No line items detected. Manual verification is required."
        )

    elif invoice_total is not None:
        difference = round(invoice_total - calculated_total, 2)

        if abs(difference) > 0.01:
            warnings.append(
                "Line-item total does not match the invoice total. "
                "Tax, discounts or missing items may explain the difference."
            )

    return {
        "status": (
            "Needs Human Review"
            if errors or warnings
            else "Ready for Human Verification"
        ),
        "errors": errors,
        "warnings": warnings,
        "is_valid": len(errors) == 0 and len(warnings) == 0,
        "calculated_total": round(calculated_total, 2),
        "invoice_total": invoice_total,
        "difference": difference
    }
