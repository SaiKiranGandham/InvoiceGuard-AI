
import uuid
from pathlib import Path

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

from services.invoice_extractor import process_invoice
from services.database import (
    initialize_database,
    check_duplicate,
    save_invoice
)
from services.validation import validate_invoice

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"

ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "jpeg"}
MAX_FILE_SIZE = 10 * 1024 * 1024

UPLOAD_FOLDER.mkdir(exist_ok=True)

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = str(UPLOAD_FOLDER)
app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE

initialize_database()


def allowed_file(filename):
    return Path(filename).suffix.lower().lstrip(".") in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        file = request.files.get("invoice")

        if not file or not file.filename:
            return render_template(
                "index.html",
                error="Please select an invoice."
            )

        if not allowed_file(file.filename):
            return render_template(
                "index.html",
                error="Please upload a PDF, PNG, JPG or JPEG invoice."
            )

        original_name = secure_filename(file.filename)
        extension = Path(original_name).suffix.lower()

        unique_name = f"{uuid.uuid4().hex}{extension}"
        saved_path = UPLOAD_FOLDER / unique_name

        file.save(saved_path)

        try:
            if extension != ".pdf":
                raise ValueError(
                    "Image OCR is not configured yet. Please upload a PDF invoice."
                )

            invoice_data = process_invoice(saved_path)

            validation = validate_invoice(invoice_data)

            vendor = invoice_data.get("vendor_name")
            invoice_number = invoice_data.get("invoice_number")

            duplicate = False

            if vendor and invoice_number:
                duplicate = check_duplicate(vendor, invoice_number)

            if duplicate:
                message = "Duplicate invoice detected! Human review required."

            elif not validation["is_valid"]:
                message = "Invoice has missing or invalid fields. Human review required."

            else:
                save_invoice(invoice_data, original_name)
                message = "Invoice extracted and saved. Human verification required."

            return render_template(
                "result.html",
                filename=original_name,
                invoice=invoice_data,
                validation=validation,
                duplicate=duplicate,
                message=message
            )

        except Exception as error:
            return render_template(
                "result.html",
                filename=original_name,
                invoice=None,
                validation=None,
                duplicate=False,
                message=f"Extraction needs attention: {error}"
            )

    return render_template("index.html")


@app.errorhandler(413)
def file_too_large(error):
    return render_template(
        "index.html",
        error="File is too large. Maximum allowed size is 10 MB."
    ), 413


if __name__ == "__main__":
    app.run(debug=True)
