import httpx


BASE_URL = "http://127.0.0.1:8000"


def get(path: str):
    response = httpx.get(
        f"{BASE_URL}{path}"
    )
    response.raise_for_status()
    return response.json()


def post(path: str, data: dict | None = None):
    response = httpx.post(
        f"{BASE_URL}{path}",
        json=data
    )
    response.raise_for_status()
    return response.json()


def put(path: str, data: dict):
    response = httpx.put(
        f"{BASE_URL}{path}",
        json=data
    )
    response.raise_for_status()
    return response.json()


def delete(path: str):
    response = httpx.delete(
        f"{BASE_URL}{path}"
    )
    response.raise_for_status()
    return response.json()