import pytest
from django.core.management import call_command

from fraud_api.models import Customer


@pytest.mark.django_db
def test_global_dashboard_renders(client):
    call_command("seed_demo_data")

    response = client.get("/dashboard/")

    assert response.status_code == 200
    assert b"Fraud Operations Dashboard" in response.content
    assert b"Monthly fraud trend" in response.content
    assert b"Users and rules" in response.content
    assert b"Fraud reduction" in response.content
    assert b"Northstar Bank" in response.content
    assert b"Business users" in response.content


@pytest.mark.django_db
def test_customer_dashboard_renders_customer_scope(client):
    call_command("seed_demo_data")
    customer = Customer.objects.get(external_id="cust_demo_001")

    response = client.get(f"/dashboard/customers/{customer.id}/")

    assert response.status_code == 200
    assert customer.full_name.encode("utf-8") in response.content
    assert b"Customer-specific fraud performance" in response.content
    assert b"Recent transactions" in response.content
    assert b"Risk Analyst" in response.content
