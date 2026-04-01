
from pydantic import BaseModel
from typing import List

class AnalysisResult(BaseModel):
    description: str
    observations: List[str]
    issues: List[str]
    confidence: str
    disclaimer: str


class APIResponse(BaseModel):
    status: str
    data: AnalysisResult | None = None
    message: str | None = None