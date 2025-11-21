from pydantic import BaseModel, field_validator
from typing import List, Optional

class W2Data(BaseModel):
    employer_name: Optional[str] = None
    employer_ein: Optional[str] = None
    wages: float = 0.0
    federal_withheld: float = 0.0
    social_sec_wages: Optional[float] = None
    medicare_wages: Optional[float] = None

    @field_validator('wages', 'federal_withheld', mode='before')
    @classmethod
    def to_float(cls, v):
        if v is None: return 0.0
        if isinstance(v, (int, float)): return float(v)
        return float(str(v).replace(',', '').strip())

class NEC1099Data(BaseModel):
    payer_name: Optional[str] = None
    payer_tin: Optional[str] = None
    nonemployee_comp: float = 0.0
    federal_withheld: float = 0.0

    @field_validator('nonemployee_comp', 'federal_withheld', mode='before')
    @classmethod
    def to_float(cls, v):
        if v is None: return 0.0
        if isinstance(v, (int, float)): return float(v)
        return float(str(v).replace(',', '').strip())

class INT1099Data(BaseModel):
    payer_name: Optional[str] = None
    payer_tin: Optional[str] = None
    interest_income: float = 0.0
    federal_withheld: float = 0.0

    @field_validator('interest_income', 'federal_withheld', mode='before')
    @classmethod
    def to_float(cls, v):
        if v is None: return 0.0
        if isinstance(v, (int, float)): return float(v)
        return float(str(v).replace(',', '').strip())

class TaxInput(BaseModel):
    filing_status: str = "single"
    dependents: int = 0
    w2s: List[W2Data] = []
    nec1099s: List[NEC1099Data] = []
    int1099s: List[INT1099Data] = []

class TaxResult(BaseModel):
    agi: float
    taxable_income: float
    total_tax: float
    withholding: float
    refund: float
    amount_due: float
    log: List[str] = []
