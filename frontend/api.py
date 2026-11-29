import os

import requests

BASE_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
TIMEOUT = 60  # the first MRI prediction can be slow


class ApiError(Exception):
    """Carries a message that is safe to show to the user."""

    def __init__(self, message, status=None):
        super().__init__(message)
        self.status = status


def _headers(token):
    return {"Authorization": f"Bearer {token}"} if token else {}


def _check(response):
    if response.ok:
        return response.json()
    try:
        detail = response.json().get("detail", "Something went wrong.")
    except ValueError:
        detail = "Something went wrong."
    if isinstance(detail, list):  # validation errors from FastAPI
        detail = "; ".join(
            f"{'.'.join(str(p) for p in d['loc'][1:])}: {d['msg']}" for d in detail
        )
    raise ApiError(detail, response.status_code)


def _request(method, path, token=None, **kwargs):
    try:
        response = requests.request(
            method, BASE_URL + path, headers=_headers(token), timeout=TIMEOUT, **kwargs
        )
    except requests.exceptions.ConnectionError:
        raise ApiError("Can't reach the server. Is the backend running?")
    except requests.exceptions.Timeout:
        raise ApiError("The server took too long to answer. Please try again.")
    return _check(response)


def register(username, password):
    return _request("POST", "/auth/register", json={"username": username, "password": password})


def login(username, password):
    data = _request("POST", "/auth/login", data={"username": username, "password": password})
    return data["access_token"]


def me(token):
    return _request("GET", "/auth/me", token)


def list_patients(token):
    return _request("GET", "/patients", token)


def create_patient(token, name, age):
    return _request("POST", "/patients", token, json={"name": name, "age": age})


def history(token, patient_id):
    return _request("GET", f"/patients/{patient_id}/predictions", token)


def predict_diabetes(token, patient_id, vitals):
    return _request(
        "POST", "/predict/diabetes", token, json=vitals, params={"patient_id": patient_id}
    )


def predict_tumor(token, patient_id, filename, content, content_type):
    return _request(
        "POST", "/predict/brain-tumor", token,
        files={"file": (filename, content, content_type)},
        params={"patient_id": patient_id},
    )