# Credit Card Statement Parser

## Objective
This project implements a PDF parser that extracts key information from credit card statements
issued by multiple banks. The goal is to handle real-world statement formats and demonstrate
PDF text extraction and pattern-based data parsing.

## Supported Credit Card Issuers
- HDFC Credit Card
- ICICI Bank Credit Card
- SBI Credit Card
- Axis Bank Credit Card
- American Express (AmEx)

## Extracted Data Points
For each credit card statement, the following details are extracted:
1. Cardholder Name
2. Card Last 4 Digits
3. Statement Period / Billing Cycle
4. Payment Due Date
5. Total Amount Due


## Tech Stack
- Python 3
- PyPDF2
- Regular Expressions (re module)

## How It Works
1. Each PDF is read using PyPDF2.
2. Text is extracted page by page.
3. Bank-specific regex patterns are applied to locate required fields.
4. Safe parsing logic is used to avoid runtime errors if a field is missing.
5. Extracted data is displayed in a clean, readable format.

## How to Run
1. Install dependencies:
```bash
pip install -r requirements.txt

