# InvoiceGuard AI – Verification Log

**Project:** InvoiceGuard AI  
**Test Date:** 14 December 2026  
**Environment:** Local Windows development environment  
**Framework:** Python Flask  
**Database:** SQLite  

## Test Results

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-01 | Valid invoice | Extract invoice details and calculate totals correctly | Extracted all fields; total ₹1,500 matched calculated total ₹1,500 | PASS |
| TC-02 | Duplicate invoice | Detect an existing vendor and invoice number combination | Duplicate INV-1001 detected | PASS |
| TC-03 | Missing invoice number | Flag missing invoice number for human review | Missing invoice number correctly identified | PASS |
| TC-04 | Incorrect invoice total | Identify a mismatch between invoice and line-item totals | Invoice total ₹500; calculated total ₹400; difference ₹100 | PASS |
| TC-05 | Non-invoice document | Reject documents that do not appear to be invoices | Non-invoice document rejected | PASS |

## Detailed Observations

### TC-01: Valid Invoice
- Vendor: ABC Technologies
- Invoice Number: INV-1001
- Invoice Total: ₹1,500
- Calculated Total: ₹1,500
- Difference: ₹0
- Result: Invoice extracted and saved successfully.

### TC-02: Duplicate Invoice
- Vendor: ABC Technologies
- Invoice Number: INV-1001
- Result: Duplicate invoice detected and flagged for human review.

### TC-03: Missing Invoice Number
- Vendor: XYZ Solutions
- Result: Missing invoice number detected and human review required.

### TC-04: Total Mismatch
- Vendor: Tech World
- Invoice Total: ₹500
- Calculated Line-item Total: ₹400
- Difference: ₹100
- Result: Total mismatch warning generated.

### TC-05: Non-Invoice Document
- Document: Student information / examination admit card sample.
- Result: Document rejected because it did not meet the invoice identification check.

## Overall Result

- Total test cases: 5
- Passed: 5
- Failed: 0

**Conclusion:** The tested application successfully demonstrated PDF text extraction, invoice field extraction, line-item extraction, total verification, duplicate detection, missing-field validation, and rejection of unrelated documents.

**Limitation:** Current extraction uses PDF text extraction and rule-based patterns. Scanned-image OCR and AI/LLM-based extraction have not yet been implemented. Human verification is required before invoice approval.