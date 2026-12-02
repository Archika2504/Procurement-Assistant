from ..api.client import get, post, put, delete


def create_user(
    name: str,
    email: str,
    department_id: int,
    role: str
):
    return post(
        "/users/",
        {
            "name": name,
            "email": email,
            "department_id": department_id,
            "role": role
        }
    )


def get_users():
    return get("/users/")


def get_user(user_id: int):
    return get(
        f"/users/{user_id}"
    )


def update_user(
    user_id: int,
    name: str,
    email: str,
    department_id: int,
    role: str
):
    return put(
        f"/users/{user_id}",
        {
            "name": name,
            "email": email,
            "department_id": department_id,
            "role": role
        }
    )


def delete_user(user_id: int):
    return delete(
        f"/users/{user_id}"
    )