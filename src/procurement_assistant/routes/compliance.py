from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from procurement_assistant.database.connections import get_db
from procurement_assistant.database.models import (
    ProcurementRequest,
    ComplianceResult,
)


router = APIRouter(
    prefix="/compliance",
    tags=["Compliance"]
)


def normalize_level(level: str) -> str:
    return level.lower().replace("_", " ").strip()


@router.post("/{request_id}")
def run_compliance_check(
    request_id: int,
    db: Session = Depends(get_db)
):

    # -----------------------------------------
    # 1. Get procurement request
    # -----------------------------------------

    request = (
        db.query(ProcurementRequest)
        .filter(
            ProcurementRequest.id == request_id
        )
        .first()
    )

    if not request:

        return {
            "success": False,
            "message": (
                f"Procurement request "
                f"{request_id} not found."
            )
        }

    violations = []
    warnings = []

    # -----------------------------------------
    # 2. Calculate total amount
    # -----------------------------------------

    total_amount = sum(
        item.quantity * item.unit_price
        for item in request.items
    )

    # -----------------------------------------
    # 3. Business justification
    # -----------------------------------------

    if not request.business_justification:

        violations.append(
            "Business justification is required."
        )

    # -----------------------------------------
    # 4. Determine requirements
    # -----------------------------------------

    if total_amount <= 50_000:

        required_approval = "Department Manager"
        required_quotations = 0
        procurement_review_required = False

    elif total_amount <= 200_000:

        required_approval = "Procurement Manager"
        required_quotations = 2
        procurement_review_required = False

    elif total_amount <= 500_000:

        required_approval = "Senior Manager"
        required_quotations = 3
        procurement_review_required = False

    else:

        required_approval = "Procurement Admin"
        required_quotations = 3
        procurement_review_required = True

    # -----------------------------------------
    # 5. Vendor check
    # -----------------------------------------

    if request.vendor is None:

        violations.append(
            "Vendor is required."
        )

    elif not request.vendor.is_approved:

        if not request.exception_type:

            violations.append(
                f"Vendor '{request.vendor.name}' "
                "is not approved."
            )

        else:

            warnings.append(
                f"Vendor '{request.vendor.name}' "
                "is not approved; exception handling "
                "is required."
            )

    # -----------------------------------------
    # 6. Exception check
    # -----------------------------------------

    exception_valid = False

    if request.exception_type:

        if request.exception_type not in [
            "sole_source",
            "emergency"
        ]:

            violations.append(
                "Invalid procurement exception type."
            )

        elif not request.exception_justification:

            violations.append(
                "Exception justification is required."
            )

        else:

            exception_valid = True

            warnings.append(
                f"{request.exception_type} exception "
                "has been documented."
            )

    # -----------------------------------------
    # 7. Quotation check
    # -----------------------------------------

    quotation_count = len(
        request.quotations
    )

    if required_quotations > 0:

        if quotation_count < required_quotations:

            if exception_valid:

                warnings.append(
                    f"{quotation_count} quotation(s) "
                    f"provided; {required_quotations} "
                    "normally required, but an exception "
                    "has been documented."
                )

            else:

                violations.append(
                    f"This procurement requires at least "
                    f"{required_quotations} quotations, "
                    f"but only {quotation_count} "
                    "were provided."
                )

    # -----------------------------------------
    # 8. Approval check
    # -----------------------------------------

    approved_levels = [
        normalize_level(
            approval.approval_level
        )
        for approval in request.approvals
        if approval.status.lower() == "approved"
    ]

    required_approval_normalized = normalize_level(
        required_approval
    )

    if (
        required_approval_normalized
        not in approved_levels
    ):

        violations.append(
            f"Required approval "
            f"'{required_approval}' "
            "has not been obtained."
        )

    # -----------------------------------------
    # 9. Procurement review
    # -----------------------------------------

    if procurement_review_required:

        warnings.append(
            "Formal procurement review is required "
            "for purchases above ₹500,000."
        )

    elif total_amount > 200_000:

        warnings.append(
            "Procurement review is required for "
            "this purchase according to the policy."
        )

    # -----------------------------------------
    # 10. Compliance status
    # -----------------------------------------

    if violations:

        status = "failed"

    else:

        status = "passed"

    # -----------------------------------------
    # 11. Save compliance result
    # -----------------------------------------

    existing_result = (
        db.query(ComplianceResult)
        .filter(
            ComplianceResult.request_id == request_id
        )
        .first()
    )

    violations_text = (
        ", ".join(violations)
        if violations
        else None
    )

    warnings_text = (
        ", ".join(warnings)
        if warnings
        else None
    )

    if existing_result:

        existing_result.status = status
        existing_result.violations = violations_text
        existing_result.warnings = warnings_text

        compliance = existing_result

    else:

        compliance = ComplianceResult(
            request_id=request_id,
            status=status,
            violations=violations_text,
            warnings=warnings_text
        )

        db.add(compliance)

    db.commit()
    db.refresh(compliance)

    # -----------------------------------------
    # 12. Response
    # -----------------------------------------

    return {
        "success": True,
        "data": {
            "request_id": request_id,
            "status": status,
            "total_amount": total_amount,
            "quotation_count": quotation_count,
            "required_quotations": required_quotations,
            "required_approval": required_approval,
            "approved_levels": approved_levels,
            "procurement_review_required": (
                procurement_review_required
            ),
            "exception_type": (
                request.exception_type
            ),
            "exception_justification": (
                request.exception_justification
            ),
            "violations": violations,
            "warnings": warnings
        }
    }