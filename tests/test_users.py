import pytest
from .fixtures import client, existing_user, auth_token, auth_headers
from fastapi.testclient import TestClient
from app.main import app

    
def test_register_user(client, existing_user):
    response = client.post(
        "/users/",
        json=existing_user,
    )
    assert response.status_code == 409

def test_login(existing_user):
    response = client.post(
        "/authentication/login",
        json={"username": existing_user["email"],"password":existing_user["password"]},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

