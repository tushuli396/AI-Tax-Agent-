import pdfplumber, re
from typing import Dict

def parse_w2(path: str) -> Dict:
    out = {"employer_name": None, "employer_ein": None, "wages": 0.0, "federal_withheld": 0.0}
    try:
        with pdfplumber.open(path) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        ein_match = re.search(r"EIN[:\s]*([0-9-]{9,})", text, re.I)
        wages_match = re.search(r"Box\s*1[^\d]*([\d,]+\.?\d*)", text, re.I)
        fed_match = re.search(r"Box\s*2[^\d]*([\d,]+\.?\d*)", text, re.I)
        if ein_match:
            out["employer_ein"] = ein_match.group(1)
        if wages_match:
            out["wages"] = float(wages_match.group(1).replace(',', ''))
        if fed_match:
            out["federal_withheld"] = float(fed_match.group(1).replace(',', ''))
    except Exception:
        pass
    return out
