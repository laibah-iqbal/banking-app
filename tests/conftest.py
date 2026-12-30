import pytest
import uuid
from fastapi.testclient import TestClient
from . import helper_functions as f
from app.main import app

# FUNCTION FIXTURES

@pytest.fixture
def make_user():
    return f._make_user


@pytest.fixture
def get_auth_token():
    return f._get_auth_token


def get_auth_headers():
    return f._get_auth_headers




@pytest.fixture()
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture
def new_user():
    return f.make_user()


@pytest.fixture
def auth_headers(client, new_user):
    response = client.post("/users", json=new_user)  # must exist before login
    assert response.status_code == 201
    token = f._get_auth_token(client, new_user)
    return f._get_auth_headers(token)


@pytest.fixture
def account_iban(client, auth_headers):
    return f._get_account_iban(client, auth_headers)

        
@pytest.fixture
def deposit_request(account_iban):
    return f._create_transaction_request(account_iban, txn_type="deposit", amount=100)


@pytest.fixture
def withdrawal_request(account_iban):
    return f._create_transaction_request(account_iban, txn_type="withdrawal", amount=50)


@pytest.fixture
def target_account_iban(client):
    target_user = f._make_user()
    response = client.post("/users", json=target_user)
    assert response.status_code == 201
    token = f._get_auth_token(client, target_user)
    target_auth_headers = f._get_auth_headers(token)
    return f._get_account_iban(client, target_auth_headers)
        
        
@pytest.fixture
def transfer_request(account_iban, target_account_iban):
    return f._create_transfer_request(account_iban, target_account_iban, amount=50)


    


    
