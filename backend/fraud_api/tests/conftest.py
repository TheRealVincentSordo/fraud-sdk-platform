import pytest
from rest_framework.test import APIClient

from fraud_api.models import ApiKey


@pytest.fixture
def api_key():
    _, raw_key = ApiKey.create_key("tests")
    return raw_key


@pytest.fixture
def client(api_key):
    client = APIClient()
    client.credentials(HTTP_AUTHORIZATION=f"Bearer {api_key}")
    return client
