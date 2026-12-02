from ..api.client import get, post, put


def create_approval(
    request_id: int,
    approver_id: int,
    approval_level: str,
    status: str,
    comment: str
):
    return post(
        "/approvals/",
        {
            "request_id": request_id,
            "approver_id": approver_id,
            "approval_level": approval_level,
            "status": status,
            "comment": comment
        }
    )


def get_request_approvals(
    request_id: int
):
    return get(
        f"/approvals/request/{request_id}"
    )


def update_approval(
    approval_id: int,
    status: str,
    comment: str
):
    return put(
        f"/approvals/{approval_id}",
        {
            "status": status,
            "comment": comment
        }
    )