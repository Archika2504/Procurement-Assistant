from datetime import datetime

from pydantic import BaseModel


class ComplianceResultResponse(BaseModel):
    id: int
    request_id: int
    status: str
    violations: str | None
    warnings: str | None
    checked_at: datetime

    class Config:
        from_attributes = True