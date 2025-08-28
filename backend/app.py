from flask import Flask, jsonify, request, send_from_directory
import os
import json
from Parsing import parse_invoice

app = Flask(__name__)

DATA_FILE = "invoices.json"
PDFS_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "pdfs"))  # Parent folder csv

# Helpers to load and save invoice data in JSON
def load_invoices():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_invoices(invoices):
    with open(DATA_FILE, "w") as f:
        json.dump(invoices, f, indent=2)

def find_invoice(invoices, invoice_id):
    for inv in invoices:
        if str(inv.get("id")) == str(invoice_id):
            return inv
    return None

@app.route("/invoices", methods=["GET"])
def list_invoices():
    invoices = load_invoices()
    for inv in invoices:
        pdf_filename = inv.get("pdf_filename", "")
        pdf_path = os.path.join(PDFS_FOLDER, pdf_filename)
        inv["pdf_url"] = f"/pdfs/{pdf_filename}" if os.path.exists(pdf_path) else None
    return jsonify(invoices)

@app.route("/download/<invoice_id>", methods=["POST"])
def download_invoice(invoice_id):
    invoices = load_invoices()
    invoice = find_invoice(invoices, invoice_id)
    if not invoice:
        return jsonify({"error": "Invoice not found"}), 404
    # TODO: Insert your PDF download automation code here
    # For demo, just mark download as success and set pdf filename
    invoice["download_status"] = "Success"
    invoice["pdf_filename"] = f"{invoice_id}.pdf"
    save_invoices(invoices)
    return jsonify({"status": "Download triggered"})

@app.route("/parse/<invoice_id>", methods=["POST"])
def parse_invoice_endpoint(invoice_id):
    invoices = load_invoices()
    invoice = find_invoice(invoices, invoice_id)
    if not invoice or not invoice.get("pdf_filename"):
        if invoice:
            invoice["parse_status"] = "Error"
            save_invoices(invoices)
        return jsonify({"error": "PDF not found or invoice missing"}), 404
    pdf_path = os.path.join(PDFS_FOLDER, invoice["pdf_filename"])
    if not os.path.isfile(pdf_path):
        invoice["parse_status"] = "Error"
        save_invoices(invoices)
        return jsonify({"error": "PDF file missing"}), 404
    data = parse_invoice(pdf_path)
    invoice.update({
        "invoice_no": data.get("invoice_no"),
        "date": data.get("date"),
        "airline": data.get("airline"),
        "amount": data.get("amount"),
        "gstin": data.get("gstin"),
        "parse_status": "Success"
    })
    save_invoices(invoices)
    return jsonify({"status": "Parsing completed", "data": data})

# Serve invoice PDFs
@app.route("/pdfs/<filename>")
def serve_pdf(filename):
    return send_from_directory(PDFS_FOLDER, filename)

if __name__ == "__main__":
    if not os.path.exists(PDFS_FOLDER):
        os.makedirs(PDFS_FOLDER)
    if not os.path.exists(DATA_FILE):
        # Init sample empty
        save_invoices([])
    app.run(debug=True)
