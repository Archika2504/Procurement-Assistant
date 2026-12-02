from ..api.client import get, post, delete


def create_quotation(
    request_id: int,
    vendor_id: int,
    quoted_amount: float
):
    return post(
        "/quotations/",
        {
            "request_id": request_id,
            "vendor_id": vendor_id,
            "quoted_amount": quoted_amount
        }
    )


def get_request_quotations(
    request_id: int
):
    return get(
        f"/quotations/request/{request_id}"
    )


def delete_quotation(
    quotation_id: int
):
    return delete(
        f"/quotations/{quotation_id}"
    )