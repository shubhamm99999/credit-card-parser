from parsers.hdfc_parser import parse_hdfc
from parsers.icici_parser import parse_icici
from parsers.sbi_parser import parse_sbi
from parsers.axis_parser import parse_axis
from parsers.amex_parser import parse_amex


def main():
    statements = [
        ("HDFC", "ccstat/hdfc.pdf", parse_hdfc),
        ("ICICI", "ccstat/icici.pdf", parse_icici),
        ("SBI", "ccstat/sbi.pdf", parse_sbi),
        ("AXIS", "ccstat/axis.pdf", parse_axis),
        ("AMEX", "ccstat/amex.pdf", parse_amex),
    ]

    for bank, file_path, parser in statements:
        print("\n" + "=" * 50)
        print(f" {bank} CREDIT CARD STATEMENT")
        print("=" * 50)

        try:
            data = parser(file_path)
            for key, value in data.items():
                print(f"{key}: {value}")
        except Exception as e:
            print(f" Error parsing {bank}: {e}")


if __name__ == "__main__":
    main()
