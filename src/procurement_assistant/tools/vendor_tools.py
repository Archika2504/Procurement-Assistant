from ..api.client import get, post, put, delete


def create_vendor(
    name: str,
    category: str,
    is_approved: bool
):
    return post(
        "/vendors/",
        {
            "name": name,
            "category": category,
            "is_approved": is_approved
        }
    )


def get_vendors():
    return get("/vendors/")


def get_vendor(vendor_id: int):
    return get(
        f"/vendors/{vendor_id}"
    )


def update_vendor(
    vendor_id: int,
    name: str,
    category: str,
    is_approved: bool
):
    return put(
        f"/vendors/{vendor_id}",
        {
            "name": name,
            "category": category,
            "is_approved": is_approved
        }
    )


def delete_vendor(vendor_id: int):
    return delete(
        f"/vendors/{vendor_id}"
    )