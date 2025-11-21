import pdfplumber, re
from typing import Dict

def parse_1099_int(path: str) -> Dict:
    out = {"payer_name": None, "payer_tin": None, "interest_income": 0.0, "federal_withheld": 0.0}
    try:
        with pdfplumber.open(path) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        int_match = re.search(r"Interest\s+income[^\d]*([\d,]+\.?\d*)", text, re.I)
        fed_match = re.search(r"Federal\s+income\s+tax\s+withheld[^\d]*([\d,]+\.?\d*)", text, re.I)
        if int_match:
            out["interest_income"] = float(int_match.group(1).replace(',', ''))
        if fed_match:
            out["federal_withheld"] = float(fed_match.group(1).replace(',', ''))
    except Exception:
        pass
    return out
