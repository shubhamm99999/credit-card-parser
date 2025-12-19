from PyPDF2 import PdfReader
import re

def safe_search(pattern, text):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else "Not Found"

def parse_sbi(pdf_path):
    reader = PdfReader(pdf_path)
    text = "".join(page.extract_text() or "" for page in reader.pages)

    return {
        "Bank": "SBI",
        "Cardholder Name": safe_search(r"Card Holder Name:\s*(.+)", text),
        "Card Last 4 Digits": safe_search(r"XXXX XXXX XXXX\s*(\d{4})", text),
        "Statement Period": safe_search(r"Statement Period:\s*(.+)", text),
        "Payment Due Date": safe_search(r"Payment Due Date:\s*(.+)", text),
        "Total Amount Due": safe_search(r"Total Payment Due:\s*₹([\d,]+\.\d{2})", text)
    }
