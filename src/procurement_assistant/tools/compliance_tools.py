from ..api.client import post


def check_compliance(request_id: int):
    return post(
        f"/compliance/{request_id}"
    )