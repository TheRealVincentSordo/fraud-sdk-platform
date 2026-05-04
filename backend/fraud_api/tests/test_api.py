import pytest
from django.core.management import call_command

from fraud_api.models import Customer, CustomerUser, RiskRule, Transaction


@pytest.mark.django_db
def test_create_customer(client):
    response = client.post("/api/v1/customers", {"external_id": "cust_1", "email": "a@example.com"}, format="json")

    assert response.status_code == 201
    assert response.data["external_id"] == "cust_1"


@pytest.mark.django_db
def test_list_customers(client):
    Customer.objects.create(external_id="cust_1")

    response = client.get("/api/v1/customers")

    assert response.status_code == 200
    assert response.data["count"] == 1


@pytest.mark.django_db
def test_create_transaction(client):
    customer = Customer.objects.create(external_id="cust_1")
    user = CustomerUser.objects.create(
        customer=customer,
        external_id="user_1",
        email="analyst@example.com",
        full_name="Fraud Analyst",
    )

    response = client.post(
        "/api/v1/transactions",
        {"external_id": "txn_1", "customer": str(customer.id), "user": str(user.id), "amount_cents": 2500, "merchant": "Bookshop"},
        format="json",
    )

    assert response.status_code == 201
    assert response.data["status"] == "pending"
    assert str(response.data["user"]) == str(user.id)


@pytest.mark.django_db
def test_create_customer_user(client):
    customer = Customer.objects.create(external_id="cust_1", full_name="Northstar Bank")

    response = client.post(
        "/api/v1/customer-users",
        {
            "customer": str(customer.id),
            "external_id": "user_1",
            "email": "risk@northstarbank.example",
            "full_name": "Maya Northstar",
            "role": "Risk Analyst",
        },
        format="json",
    )

    assert response.status_code == 201
    assert response.data["external_id"] == "user_1"


@pytest.mark.django_db
def test_evaluate_fraud_decision(client):
    customer = Customer.objects.create(external_id="cust_1", email=None)
    transaction = Transaction.objects.create(
        external_id="txn_1",
        customer=customer,
        amount_cents=150000,
        merchant="Electronics",
    )

    response = client.post("/api/v1/fraud-decisions/evaluate", {"transaction_id": str(transaction.id)}, format="json")

    assert response.status_code == 201
    assert response.data["score"] == 40
    assert response.data["decision"] == "review"


@pytest.mark.django_db
def test_auth_required():
    from rest_framework.test import APIClient

    response = APIClient().get("/api/v1/customers")

    assert response.status_code == 401
    assert response.data["error"]["code"] == "authentication_failed"


@pytest.mark.django_db
def test_invalid_api_key_rejected():
    from rest_framework.test import APIClient

    client = APIClient()
    client.credentials(HTTP_AUTHORIZATION="Bearer bad")

    response = client.get("/api/v1/customers")

    assert response.status_code == 401
    assert response.data["error"]["code"] == "authentication_failed"


@pytest.mark.django_db
def test_idempotent_post_returns_same_response(client):
    headers = {"HTTP_IDEMPOTENCY_KEY": "customer-create-1"}
    payload = {"external_id": "cust_1", "email": "a@example.com"}

    first = client.post("/api/v1/customers", payload, format="json", **headers)
    second = client.post("/api/v1/customers", payload, format="json", **headers)

    assert first.status_code == 201
    assert second.status_code == 201
    assert second.data["id"] == first.data["id"]
    assert Customer.objects.count() == 1


@pytest.mark.django_db
def test_reused_idempotency_key_with_different_payload_returns_409(client):
    headers = {"HTTP_IDEMPOTENCY_KEY": "customer-create-1"}

    client.post("/api/v1/customers", {"external_id": "cust_1"}, format="json", **headers)
    response = client.post("/api/v1/customers", {"external_id": "cust_2"}, format="json", **headers)

    assert response.status_code == 409
    assert response.data["error"]["code"] == "idempotency_key_reused"


@pytest.mark.django_db
def test_risk_rule_changes_decision_score(client):
    customer = Customer.objects.create(external_id="cust_1", email="a@example.com")
    transaction = Transaction.objects.create(
        external_id="txn_1",
        customer=customer,
        amount_cents=5000,
        merchant="Shop",
        ip_address="203.0.113.10",
    )
    RiskRule.objects.create(
        name="Blocked IPs",
        rule_type="ip_blocklist",
        config={"ips": ["203.0.113.10"]},
        is_active=True,
    )

    response = client.post("/api/v1/fraud-decisions/evaluate", {"transaction_id": str(transaction.id)}, format="json")

    assert response.status_code == 201
    assert response.data["score"] == 40
    assert response.data["decision"] == "review"
    assert "ip_blocklisted" in response.data["reasons"]


@pytest.mark.django_db
def test_openapi_schema_generation_succeeds(tmp_path):
    output = tmp_path / "openapi.yaml"

    call_command("spectacular", file=str(output))

    assert output.exists()
    assert "Fraud SDK Platform API" in output.read_text()
