import pytest
import uuid
from fastapi.testclient import TestClient
from . import helper_functions as f
from app.main import app

client = TestClient(app)

# Test deposit, withdrawal, transfer
# Test negative values
# Test using someone else's account
# Test using new/same idempotency key
# Test cached response working
# Test all repsonses


def test_deposit(client, auth_headers, deposit_request):
    response = client.post(
        "/transactions",
        json=deposit_request,
        headers={**auth_headers, "Idempotency-Key": str(uuid.uuid4())},
    )
    assert response.status_code in (200, 202)


def test_withdrawal(client, auth_headers, deposit_request, withdrawal_request):
    client.post(
        "/transactions",
        json=deposit_request,
        headers={**auth_headers, "Idempotency-Key": str(uuid.uuid4())},
    )
    response = client.post(
        "/transactions",
        json=withdrawal_request,
        headers={**auth_headers, "Idempotency-Key": str(uuid.uuid4())},
    )
    assert response.status_code in (200, 202)


def test_transfer(client, auth_headers, transfer_request):
    response = client.post(
        "/transactions",
        json=transfer_request,
        headers={**auth_headers, "Idempotency-Key": str(uuid.uuid4())},
    )
    assert response.status_code in (200, 202)


def test_depositing_in_someone_elses_account(client, auth_headers):
    # create new user
    alice = f._make_user()
    response = client.post("/users", json=alice)
    assert response.status_code == 201 
    # authenticate as that user and get their iban
    alice_auth_token = f._get_auth_token(client, alice)
    alice_auth_header = f._get_auth_headers(alice_auth_token)
    alice_iban = f._get_account_iban(client, alice_auth_header)
    # then use new users login to make deposit
    txn_request = f._create_transaction_request(alice_iban, "deposit", 50)
    response = client.post(
        "/transactions",
        json=txn_request,
        headers={**auth_headers, "Idempotency-Key": str(uuid.uuid4())},
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Account not authorised."


