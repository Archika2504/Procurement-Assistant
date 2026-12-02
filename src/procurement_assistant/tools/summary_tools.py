from ..api.client import get


def get_procurement_summary(
    request_id: int
):
    return get(
        f"/procurement-summary/{request_id}"
    )