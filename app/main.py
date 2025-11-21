from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse, JSONResponse, HTMLResponse
from typing import List, Optional
import os, tempfile, json

from .models import TaxInput, W2Data, NEC1099Data, INT1099Data
from .tax_engine import run_tax
from .pdf_gen import generate_summary_pdf
from .parsers.w2 import parse_w2
from .parsers.nec1099 import parse_1099_nec
from .parsers.int1099 import parse_1099_int

app = FastAPI(title="AI Tax Return Agent MVP")

@app.get("/")
def home():
    with open(os.path.join(os.path.dirname(__file__), "..", "web", "index.html"), "r") as f:
        return HTMLResponse(f.read())

@app.post("/upload")
async def upload(files: List[UploadFile] = File(None), filing_status: str = Form("single"), dependents: int = Form(0)):
    temp_dir = tempfile.mkdtemp()
    w2s = []
    nec1099s = []
    int1099s = []
    for f in files or []:
        if not f.filename:
            continue  

        path = os.path.join(temp_dir, f.filename)
        with open(path, "wb") as out:
            out.write(await f.read())
        name = f.filename.lower()
        try:
            if "w2" in name:
                data = parse_w2(path)
                w2s.append(W2Data(**data))
            elif "nec" in name:
                data = parse_1099_nec(path)
                nec1099s.append(NEC1099Data(**data))
            elif "int" in name:
                data = parse_1099_int(path)
                int1099s.append(INT1099Data(**data))
        except Exception:
            pass
    ti = TaxInput(filing_status=filing_status, dependents=dependents, w2s=w2s, nec1099s=nec1099s, int1099s=int1099s)
    result = run_tax(ti)
    pdf_path = os.path.join(temp_dir, "tax_summary.pdf")
    generate_summary_pdf(pdf_path, ti, result)
    return JSONResponse({"temp_dir": temp_dir, "result": result.model_dump()})

@app.get("/download")
def download(temp_dir: str):
    pdf_path = os.path.join(temp_dir, "tax_summary.pdf")
    return FileResponse(pdf_path, filename="tax_summary.pdf")

@app.post("/compute")
async def compute(body: dict):
    ti = TaxInput(**body)
    result = run_tax(ti)
    temp_dir = tempfile.mkdtemp()
    pdf_path = os.path.join(temp_dir, "tax_summary.pdf")
    generate_summary_pdf(pdf_path, ti, result)
    return JSONResponse({"temp_dir": temp_dir, "result": result.model_dump()})
