
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "invoiceguard.db"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS invoices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vendor_name TEXT,
                invoice_number TEXT,
                invoice_date TEXT,
                total_amount TEXT,
                filename TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(vendor_name, invoice_number)
            )
        """)


def check_duplicate(vendor_name, invoice_number):
    if not vendor_name or not invoice_number:
        return False

    with get_connection() as connection:
        result = connection.execute("""
            SELECT id FROM invoices
            WHERE LOWER(TRIM(vendor_name)) = LOWER(TRIM(?))
            AND LOWER(TRIM(invoice_number)) = LOWER(TRIM(?))
        """, (vendor_name, invoice_number)).fetchone()

    return result is not None


def save_invoice(invoice_data, filename):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO invoices (
                vendor_name,
                invoice_number,
                invoice_date,
                total_amount,
                filename
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            invoice_data.get("vendor_name"),
            invoice_data.get("invoice_number"),
            invoice_data.get("invoice_date"),
            invoice_data.get("total_amount"),
            filename
        ))
