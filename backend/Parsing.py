import pdfplumber
import re
import os

def parse_invoice(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        text = "\n".join(page.extract_text() for page in pdf.pages if page.extract_text())
    
    # Adjust regex patterns to match your PDF structure
    
    # GSTIN pattern example (from your PDF: GST No. XXXXX)
    gstin = re.search(r'GST\s+No\.?\s*([A-Z0-9]+)', text, re.I)

    # Invoice Number may appear as "INV No" or "Invoice No" or inside tables.
    # Try multiple patterns:
    invoice_no = None
    for pattern in [r'Invoice\s*No\.?\s*[:\-]?\s*(\S+)', r'INV\s*No\.?\s*[:\-]?\s*(\S+)']:
        match = re.search(pattern, text, re.I)
        if match:
            invoice_no = match.group(1)
            break
    
    # Date pattern, typical format dd/mm/yyyy or yyyy-mm-dd
    date = re.search(r'Date\s*[:\-]?\s*(\d{2}[\/\-]\d{2}[\/\-]\d{4}|\d{4}[\/\-]\d{2}[\/\-]\d{2})', text, re.I)
    
    # Airline: from invoice header (in this case fixed "THAI AIRWAYS")
    airline = "THAI AIRWAYS"  # or extract from logo/text if needed

    # Amount - often labeled "Amount" or "Total Amount"
    amount = None
    for pattern in [r'Amount\s*[:\-]?\s*([\d,]+\.\d{2})', r'Total\s*Amount\s*[:\-]?\s*([\d,]+\.\d{2})']:
        match = re.search(pattern, text, re.I)
        if match:
            amount = match.group(1)
            break
    print(f"Parsed Data from {os.path.basename(pdf_path)}: Invoice No: {invoice_no}, Date: {date.group(1) if date else 'N/A'}, Airline: {airline}, Amount: {amount}, GSTIN: {gstin.group(1) if gstin else 'N/A'}")
    
    return {
        "invoice_no": invoice_no or "",
        "date": date.group(1) if date else "",
        "airline": airline,
        "amount": amount or "",
        "gstin": gstin.group(1) if gstin else ""
    }

