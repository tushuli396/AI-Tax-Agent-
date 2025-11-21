from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from .models import TaxInput, TaxResult

def generate_summary_pdf(path: str, ti: TaxInput, tr: TaxResult):
    c = canvas.Canvas(path, pagesize=letter)
    w, h = letter
    y = h - inch
    c.setFont("Helvetica-Bold", 14)
    c.drawString(inch, y, "Tax Summary")
    y -= 0.4*inch
    c.setFont("Helvetica", 11)
    lines = [
        f"Filing status: {ti.filing_status}",
        f"Dependents: {ti.dependents}",
        f"AGI: ${tr.agi}",
        f"Taxable income: ${tr.taxable_income}",
        f"Total tax: ${tr.total_tax}",
        f"Withholding: ${tr.withholding}",
        f"Refund: ${tr.refund}",
        f"Amount due: ${tr.amount_due}",
        "Computation log:"
    ]
    for line in lines:
        c.drawString(inch, y, line)
        y -= 0.25*inch
    for entry in tr.log:
        if y < inch:
            c.showPage()
            y = h - inch
        c.drawString(inch+12, y, f"- {entry}")
        y -= 0.22*inch
    c.showPage()
    c.save()
