from datetime import datetime
from pydantic import BaseModel

class ApprovalCreate(BaseModel):
    request_id:int
    approver_id:int
    approval_level:str
    status:str="pending"
    comment:str|None=None

class ApprovalResponse(BaseModel):
    id:int
    request_id:int
    approver_id:int
    approval_level:str
    status:str
    comment:str|None
    approved_at:datetime|None

    class Config:
        from_attributes=True