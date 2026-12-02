from ..api.client import get, post, put, delete


def create_department(name: str):
    return post(
        "/departments/",
        {
            "name": name
        }
    )


def get_departments():
    return get("/departments/")


def get_department(department_id: int):
    return get(
        f"/departments/{department_id}"
    )


def update_department(
    department_id: int,
    name: str
):
    return put(
        f"/departments/{department_id}",
        {
            "name": name
        }
    )


def delete_department(
    department_id: int
):
    return delete(
        f"/departments/{department_id}"
    )