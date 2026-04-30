from pydantic import BaseModel
from typing import List

class ScanRequest(BaseModel):
    url: str

class ScanResponse(BaseModel):
    url: str
    risk_score: int
    risk_level: str
    reasons: List[str]


