import pytest

from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture(scope="session")
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture(scope="session")
def existing_user():
    return {"email": "test@gmail.com",
            "password": "password",
            "phone_number": "1234567890",
            "first_name": "Test",
            "last_name": "User",
            "date_of_birth": "2026-12-24",
            "address": "Test Address"}
    
@pytest.fixture(scope="session")
def auth_token(client: TestClient, existing_user) -> str:
    response = client.post(
        "/authentication/login",
        json={"username": existing_user["email"],"password":existing_user["password"]},
    )
    assert response.status_code == 200
    return response.json()["access_token"]


@pytest.fixture(scope="session")
def auth_headers(auth_token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {auth_token}"}



    
