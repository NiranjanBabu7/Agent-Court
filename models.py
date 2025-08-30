from pydantic import BaseModel
from typing import Optional

class Contract(BaseModel):
    user_id: str
    content: str
    date_uploaded: str

class Dispute(BaseModel):
    contract_id: str
    issue_type: str
    status: str = "Pending"
    resolution: Optional[str] = None
