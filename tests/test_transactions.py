import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# Test deposit, withdrawal, transfer
# Test negative values
# Test using someone else's account
# Test using new/same idempotency key
# Test cached response working
# Test all repsonses

   
@pytest.fixture
def deposit_request():
    return {"initiated_by":"",
            "account_id":"",
            "transaction_type":"deposit",
            "amount":"",
            "currency":"USD"}