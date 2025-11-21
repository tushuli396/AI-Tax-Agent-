# AI Tax Return Agent MVP

Goal: Upload W-2 or 1099 PDFs, parse key fields, compute 2024 1040 values, and generate a summary PDF.

## Quick start
1. Create a venv then install requirements
2. Run the server
3. Open the web UI

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
# open http://127.0.0.1:8000
```

## Notes
The PDF parsers are minimal and use keyword anchors. If OCR is needed the system tries Tesseract. You can also bypass parsing by sending JSON through the API.
