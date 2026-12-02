from ..api.client import get, post, put, delete


def create_procurement_request(
    department_id: int,
    vendor_id: int | None,
    business_justification: str,
    delivery_timeline: str,
    items: list,
    exception_type: str | None = None,
    exception_justification: str | None = None
):
    return post(
        "/procurement-requests/",
        {
            "department_id": department_id,
            "vendor_id": vendor_id,
            "business_justification": business_justification,
            "delivery_timeline": delivery_timeline,
            "items": items,
            "exception_type": exception_type,
            "exception_justification": exception_justification
        }
    )


def get_procurement_request(
    request_id: int
):
    return get(
        f"/procurement-requests/{request_id}"
    )


def get_all_procurement_requests():
    return get(
        "/procurement-requests/"
    )


def update_procurement_request(
    request_id: int,
    department_id: int,
    vendor_id: int | None,
    business_justification: str,
    delivery_timeline: str,
    items: list,
    exception_type: str | None = None,
    exception_justification: str | None = None
):
    return put(
        f"/procurement-requests/{request_id}",
        {
            "department_id": department_id,
            "vendor_id": vendor_id,
            "business_justification": business_justification,
            "delivery_timeline": delivery_timeline,
            "items": items,
            "exception_type": exception_type,
            "exception_justification": exception_justification
        }
    )


def delete_procurement_request(
    request_id: int
):
    return delete(
        f"/procurement-requests/{request_id}"
    )