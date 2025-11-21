from app.models import TaxInput, W2Data, NEC1099Data, INT1099Data
from app.tax_engine import run_tax

def test_simple_run():
    ti = TaxInput(
        filing_status="single",
        dependents=0,
        w2s=[W2Data(wages=65000, federal_withheld=7000)],
        nec1099s=[NEC1099Data(nonemployee_comp=5000, federal_withheld=0)],
        int1099s=[INT1099Data(interest_income=200, federal_withheld=0)],
    )
    tr = run_tax(ti)
    assert tr.agi > 0
    assert tr.total_tax >= 0
