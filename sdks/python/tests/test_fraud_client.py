from urllib.error import URLError

import pytest

from fraud_sdk import FraudApiError, FraudClient
from fraud_sdk.client import TransportResponse


def client_with(transport, retries=0):
    return FraudClient(
        api_key="secret",
        base_url="http://example.test",
        max_retries=retries,
        transport=transport,
        sleeper=lambda _seconds: None,
    )


def test_adds_authorization_header():
    seen = {}

    def transport(_method, _url, headers, _payload, _timeout):
        seen.update(headers)
        return TransportResponse(201, {"id": "cust_1"}, {})

    client_with(transport).create_customer({"external_id": "cust_1"})

    assert seen["Authorization"] == "Bearer secret"


def test_retries_503_then_succeeds():
    calls = 0

    def transport(_method, _url, _headers, _payload, _timeout):
        nonlocal calls
        calls += 1
        if calls == 1:
            return TransportResponse(503, {}, {})
        return TransportResponse(201, {"id": "cust_1"}, {})

    result = client_with(transport, retries=2).create_customer({"external_id": "cust_1"})

    assert calls == 2
    assert result["id"] == "cust_1"


def test_does_not_retry_400():
    calls = 0

    def transport(_method, _url, _headers, _payload, _timeout):
        nonlocal calls
        calls += 1
        return TransportResponse(400, {"error": {"code": "validation_error", "message": "bad", "details": {}}}, {})

    with pytest.raises(FraudApiError) as exc_info:
        client_with(transport, retries=2).create_customer({})

    assert calls == 1
    assert exc_info.value.status_code == 400
    assert exc_info.value.code == "validation_error"


def test_adds_idempotency_key_for_post():
    seen = {}

    def transport(_method, _url, headers, _payload, _timeout):
        seen.update(headers)
        return TransportResponse(201, {"id": "cust_1"}, {})

    client_with(transport).create_customer({"external_id": "cust_1"})

    assert seen["Idempotency-Key"]


def test_uses_explicit_idempotency_key():
    seen = {}

    def transport(_method, _url, headers, _payload, _timeout):
        seen.update(headers)
        return TransportResponse(201, {"id": "cust_1"}, {})

    client_with(transport).create_customer({"external_id": "cust_1"}, idempotency_key="fixed-key")

    assert seen["Idempotency-Key"] == "fixed-key"


def test_normalizes_api_error():
    def transport(_method, _url, _headers, _payload, _timeout):
        return TransportResponse(
            422,
            {
                "error": {"code": "validation_error", "message": "Invalid", "details": {"field": "external_id"}},
                "request_id": "req_1",
            },
            {},
        )

    with pytest.raises(FraudApiError) as exc_info:
        client_with(transport).create_customer({})

    assert exc_info.value.status_code == 422
    assert exc_info.value.code == "validation_error"
    assert exc_info.value.details == {"field": "external_id"}
    assert exc_info.value.request_id == "req_1"


def test_normalizes_network_error_after_retries():
    calls = 0

    def transport(_method, _url, _headers, _payload, _timeout):
        nonlocal calls
        calls += 1
        raise URLError("timeout")

    with pytest.raises(FraudApiError) as exc_info:
        client_with(transport, retries=1).create_customer({"external_id": "cust_1"})

    assert calls == 2
    assert exc_info.value.code == "network_error"


def test_basic_endpoint_wrappers():
    paths = []

    def transport(method, url, _headers, _payload, _timeout):
        paths.append((method, url))
        return TransportResponse(200 if method == "GET" else 201, {"ok": True}, {})

    client = client_with(transport)
    client.create_customer_user({"external_id": "user_1"})
    client.create_transaction({"external_id": "txn_1"})
    client.evaluate_fraud({"transaction_id": "txn_1"})
    client.list_risk_rules()

    assert paths == [
        ("POST", "http://example.test/api/v1/customer-users"),
        ("POST", "http://example.test/api/v1/transactions"),
        ("POST", "http://example.test/api/v1/fraud-decisions/evaluate"),
        ("GET", "http://example.test/api/v1/risk-rules"),
    ]
