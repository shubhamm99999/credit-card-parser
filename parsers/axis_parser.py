from PyPDF2 import PdfReader
import re

def safe_search(pattern, text):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else "Not Found"

def parse_axis(pdf_path):
    reader = PdfReader(pdf_path)
    text = "".join(page.extract_text() or "" for page in reader.pages)

    return {
        "Bank": "AXIS",
        "Cardholder Name": safe_search(r"Customer Name:\s*(.+)", text),
        "Card Last 4 Digits": safe_search(r"XXXX XXXX XXXX\s*(\d{4})", text),
        "Statement Period": safe_search(r"Statement Duration:\s*(.+)", text),
        "Payment Due Date": safe_search(r"Due Date:\s*(.+)", text),
        "Total Amount Due": safe_search(r"Amount Payable:\s*₹([\d,]+\.\d{2})", text)
    }
