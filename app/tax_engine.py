from .models import TaxInput, TaxResult
from typing import List

def std_deduction(filing_status: str) -> float:
    table = {
        "single": 14600.0,
        "married_filing_jointly": 29200.0,
        "married_filing_separately": 14600.0,
        "head_of_household": 21900.0,
    }
    return table.get(filing_status, 14600.0)

def tax_brackets_single():
    return [
        (11600, 0.10),
        (47150, 0.12),
        (100525, 0.22),
        (191950, 0.24),
        (243725, 0.32),
        (609350, 0.35),
        (float('inf'), 0.37),
    ]

def compute_regular_tax(taxable: float) -> float:
    brackets = tax_brackets_single()
    prev_cap = 0.0
    tax = 0.0
    for cap, rate in brackets:
        chunk = min(taxable, cap) - prev_cap
        if chunk > 0:
            tax += chunk * rate
            prev_cap = cap
        else:
            break
    return max(0.0, round(tax, 2))

def run_tax(input: TaxInput) -> TaxResult:
    log: List[str] = []
    wages = sum(w.wages for w in input.w2s)
    nec_income = sum(n.nonemployee_comp for n in input.nec1099s)
    interest = sum(i.interest_income for i in input.int1099s)
    withholding = sum(w.federal_withheld for w in input.w2s) +                   sum(n.federal_withheld for n in input.nec1099s) +                   sum(i.federal_withheld for i in input.int1099s)

    log.append(f"Wages {wages}")
    log.append(f"Nonemployee comp {nec_income}")
    log.append(f"Interest income {interest}")
    agi = wages + nec_income + interest
    log.append(f"AGI {agi}")
    sd = std_deduction(input.filing_status)
    log.append(f"Standard deduction {sd}")
    taxable = max(0.0, agi - sd)
    tax = compute_regular_tax(taxable)
    refund = max(0.0, withholding - tax)
    due = max(0.0, tax - withholding)
    return TaxResult(
        agi=round(agi, 2),
        taxable_income=round(taxable, 2),
        total_tax=tax,
        withholding=round(withholding, 2),
        refund=round(refund, 2),
        amount_due=round(due, 2),
        log=log
    )
