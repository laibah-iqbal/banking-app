import uuid
from fastapi.testclient import TestClient


def _make_user(first_name="Test"):
    unique = uuid.uuid4()
    return {
        "email": f"test-{unique}@example.com",
        "password": "password",
        "phone_number": str(unique.int)[:11],
        "first_name": first_name,
        "last_name": "User",
        "date_of_birth": "1990-01-01",
        "address": "Test Address",
    }


def _get_auth_token(client: TestClient, user: dict) -> str:
    response = client.post(
        "/login",
        data={"username": user["email"], "password": user["password"]},
    )
    assert response.status_code == 200
    return response.json()["access_token"]


def _get_auth_headers(auth_token: str):
    return {"Authorization": f"Bearer {auth_token}"}


def _get_account_iban(client: TestClient, auth_headers: dict[str, str]):
    response = client.get("/users/accounts", headers=auth_headers)
    assert response.status_code == 200
    return response.json()[0]["iban"]


def _create_transaction_request(account_iban: str, txn_type: str, amount: float):
    return {
        "account_iban": account_iban,
        "transaction_type": txn_type,
        "amount": amount,
        "currency": "USD",
    }


def _create_transfer_request(account_iban: str, target_account_iban: str, amount: float):
    return {
        "account_iban": account_iban,
        "transaction_type": "transfer",
        "amount": amount,
        "currency": "USD",
        "target_account_iban":target_account_iban
    }
