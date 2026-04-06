from pydantic import BaseModel, Field
from typing import List, Optional

class PageClassification(BaseModel):
  page_number : int
  doc_type: str = Field(description="Must be: claim_forms, cheque_or_bank_details, Identity_document, Itemized_bill, Discharge_summary, prescription, Investigation_report, cash_receipt, other")
class IDDetails(BaseModel):
  patient_name :Optional[str]
  dob: Optional[str]
  id_number : Optional[str]
  policy_number : Optional[str]
class DischargeDetails(BaseModel):
  diagnosis : Optional[str]
  admit_date : Optional[str]
  discharge_date : Optional[str]
  physician_details : Optional[str]
class BillItem(BaseModel):
  description : str
  amount : str
class BillDetails(BaseModel):
  items : List[BillItem]
  total_amount : Optional[str]
