from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from procurement_assistant.database.connections import SessionLocal
from procurement_assistant.database.models import Approval,ProcurementRequest,User
from procurement_assistant.schemas.approval import ApprovalCreate,ApprovalResponse
from ..dependencies import get_db

router=APIRouter(prefix="/approvals",tags=["Approvals"])

@router.post("/",response_model=ApprovalResponse)
def create_approval(approval:ApprovalCreate,db:Session=Depends(get_db)):
    request=db.query(ProcurementRequest).filter(ProcurementRequest.id==approval.request_id).first()
    if not request:
        raise HTTPException(status_code=404,detail="Procurement request not found")

    approver=db.query(User).filter(User.id==approval.approver_id).first()
    if not approver:
        raise HTTPException(status_code=404,detail="Approver not found")

    new_approval=Approval(
        request_id=approval.request_id,
        approver_id=approval.approver_id,
        approval_level=approval.approval_level,
        status=approval.status,
        comment=approval.comment
    )

    db.add(new_approval)
    db.commit()
    db.refresh(new_approval)

    return new_approval

@router.get("/request/{request_id}",response_model=list[ApprovalResponse])
def get_request_approvals(request_id:int,db:Session=Depends(get_db)):
    request=db.query(ProcurementRequest).filter(ProcurementRequest.id==request_id).first()
    if not request:
        raise HTTPException(status_code=404,detail="Procurement request not found")

    return db.query(Approval).filter(Approval.request_id==request_id).all()

@router.patch("/{approval_id}",response_model=ApprovalResponse)
def update_approval(approval_id:int,status:str,comment:str|None=None,db:Session=Depends(get_db)):
    approval=db.query(Approval).filter(Approval.id==approval_id).first()

    if not approval:
        raise HTTPException(status_code=404,detail="Approval not found")

    if status not in ["approved","rejected","pending"]:
        raise HTTPException(status_code=400,detail="Invalid approval status")

    approval.status=status
    approval.comment=comment

    db.commit()
    db.refresh(approval)

    return approval