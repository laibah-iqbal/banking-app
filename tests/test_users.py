import pytest
from .conftest import client, existing_user, auth_token, auth_headers
from fastapi.testclient import TestClient
from app.main import app

    
def test_register_new_user(client, new_user):
    response = client.post("/users", json=new_user)
    assert response.status_code == 201


def test_register_existing_user(client, new_user):
    client.post("/users", json=new_user)

    response = client.post("/users", json=new_user)
    assert response.status_code == 409

def test_login(client,new_user):
    client.post("/users", json=new_user)
    response = client.post(
        "/login",
        data={"username": new_user["email"],"password":new_user["password"]},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

