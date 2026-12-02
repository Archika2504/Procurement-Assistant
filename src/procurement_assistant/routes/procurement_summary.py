from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database.connections import get_db
from ..database.models import ProcurementRequest

router = APIRouter()


@router.get("/procurement-summary/{request_id}")
def get_procurement_summary(
    request_id: int,
    db: Session = Depends(get_db)
):
    # --------------------------------------------------
    # GET PROCUREMENT REQUEST
    # --------------------------------------------------

    request = (
        db.query(ProcurementRequest)
        .filter(ProcurementRequest.id == request_id)
        .first()
    )

    if not request:
        raise HTTPException(
            status_code=404,
            detail=f"Procurement request {request_id} not found"
        )

    # --------------------------------------------------
    # ITEMS
    # --------------------------------------------------

    items = []

    for item in request.items:
        item_total = item.quantity * item.unit_price

        items.append({
            "item_id": item.id,
            "item_name": item.item_name,
            "quantity": item.quantity,
            "unit_price": item.unit_price,
            "total": item_total
        })

    total_amount = sum(
        item["total"]
        for item in items
    )

    # --------------------------------------------------
    # USER / REQUESTER
    # --------------------------------------------------

    requester = None

    if request.user:
        requester = {
            "id": request.user.id,
            "name": request.user.name,
            "email": request.user.email,
            "role": request.user.role
        }

    # --------------------------------------------------
    # DEPARTMENT
    # --------------------------------------------------

    department = None

    if request.department:
        department = {
            "id": request.department.id,
            "name": request.department.name
        }

    # --------------------------------------------------
    # MAIN VENDOR
    # --------------------------------------------------

    vendor = None

    if request.vendor:
        vendor = {
            "id": request.vendor.id,
            "name": request.vendor.name,
            "category": request.vendor.category,
            "is_approved": request.vendor.is_approved
        }

    # --------------------------------------------------
    # QUOTATIONS
    # --------------------------------------------------

    quotations = []

    for quotation in request.quotations:

        quotation_vendor = None

        if quotation.vendor:
            quotation_vendor = {
                "id": quotation.vendor.id,
                "name": quotation.vendor.name,
                "category": quotation.vendor.category,
                "is_approved": quotation.vendor.is_approved
            }

        quotations.append({
            "quotation_id": quotation.id,
            "vendor": quotation_vendor,
            "quoted_amount": quotation.quoted_amount,
            "created_at": quotation.created_at
        })

    # --------------------------------------------------
    # APPROVALS
    # --------------------------------------------------

    approvals = []

    for approval in request.approvals:

        approver = None

        if approval.approver:
            approver = {
                "id": approval.approver.id,
                "name": approval.approver.name,
                "email": approval.approver.email,
                "role": approval.approver.role
            }

        approvals.append({
            "approval_id": approval.id,
            "approval_level": approval.approval_level,
            "status": approval.status,
            "comment": approval.comment,
            "approved_at": approval.approved_at,
            "approver": approver
        })

    # --------------------------------------------------
    # APPROVAL SUMMARY
    # --------------------------------------------------

    approved_count = sum(
        1
        for approval in approvals
        if approval["status"].lower() == "approved"
    )

    pending_count = sum(
        1
        for approval in approvals
        if approval["status"].lower() == "pending"
    )

    rejected_count = sum(
        1
        for approval in approvals
        if approval["status"].lower() == "rejected"
    )

    all_approved = (
        len(approvals) > 0
        and approved_count == len(approvals)
    )

    # --------------------------------------------------
    # COMPLIANCE
    # --------------------------------------------------

    compliance = None

    if request.compliance_result:

        compliance_result = request.compliance_result

        compliance = {
            "status": compliance_result.status,
            "violations": compliance_result.violations,
            "warnings": compliance_result.warnings,
            "checked_at": compliance_result.checked_at
        }

    # --------------------------------------------------
    # OVERALL STATUS
    # --------------------------------------------------

    compliance_status = None

    if compliance:
        compliance_status = compliance["status"]

    if compliance_status:
        compliance_lower = compliance_status.lower()

        if compliance_lower in ["non_compliant", "failed", "violation"]:
            overall_status = "non_compliant"

        elif rejected_count > 0:
            overall_status = "rejected"

        elif all_approved:
            overall_status = "approved"

        elif pending_count > 0:
            overall_status = "pending_approval"

        else:
            overall_status = request.status

    elif rejected_count > 0:
        overall_status = "rejected"

    elif all_approved:
        overall_status = "approved"

    elif pending_count > 0:
        overall_status = "pending_approval"

    else:
        overall_status = request.status

    # --------------------------------------------------
    # FINAL SUMMARY
    # --------------------------------------------------

    return {
        "request": {
            "id": request.id,
            "status": request.status,
            "created_at": request.created_at,
            "business_justification": request.business_justification,
            "delivery_timeline": request.delivery_timeline,
            "exception_type": request.exception_type,
            "exception_justification": request.exception_justification
        },

        "requester": requester,

        "department": department,

        "vendor": vendor,

        "items": items,

        "financial_summary": {
            "total_amount": total_amount
        },

        "quotations": {
            "count": len(quotations),
            "details": quotations
        },

        "approvals": {
            "count": len(approvals),
            "approved": approved_count,
            "pending": pending_count,
            "rejected": rejected_count,
            "all_approved": all_approved,
            "details": approvals
        },

        "compliance": compliance,

        "overall_status": overall_status
    }