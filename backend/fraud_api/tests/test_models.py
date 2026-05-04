import pytest

from fraud_api.models import ApiKey, Customer, IdempotencyRecord


@pytest.mark.django_db
def test_api_key_hashes_raw_key():
    api_key, raw_key = ApiKey.create_key("model-test")

    assert raw_key.startswith("fsk_")
    assert api_key.hashed_key != raw_key
    assert api_key.matches(raw_key)


@pytest.mark.django_db
def test_customer_external_id_is_unique():
    Customer.objects.create(external_id="cust_1")

    with pytest.raises(Exception):
        Customer.objects.create(external_id="cust_1")


@pytest.mark.django_db
def test_idempotency_record_unique_key_method_path():
    payload = {
        "key": "same-key",
        "request_method": "POST",
        "request_path": "/api/v1/customers",
        "request_hash": "abc",
        "response_status": 201,
        "response_body": {"id": "one"},
    }
    IdempotencyRecord.objects.create(**payload)

    with pytest.raises(Exception):
        IdempotencyRecord.objects.create(**payload)
