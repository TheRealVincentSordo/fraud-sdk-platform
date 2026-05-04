import pytest
from django.core.management import call_command

from fraud_api.management.commands.seed_demo_data import DEMO_API_KEY
from fraud_api.models import ApiKey, Customer, CustomerUser, FraudDecision, RiskRule, Transaction


@pytest.mark.django_db
def test_seed_demo_data_creates_interesting_records():
    call_command("seed_demo_data")

    assert Customer.objects.filter(external_id__startswith="cust_demo_").count() == 12
    assert CustomerUser.objects.filter(external_id__startswith="user_demo_").count() == 36
    assert Transaction.objects.filter(external_id__startswith="txn_demo_").count() == 108
    assert FraudDecision.objects.filter(transaction__external_id__startswith="txn_demo_").count() == 108
    assert RiskRule.objects.filter(name__startswith="Demo ").count() == 3
    assert FraudDecision.objects.filter(decision="decline").exists()
    assert FraudDecision.objects.filter(decision="review").exists()
    assert FraudDecision.objects.filter(decision="approve").exists()
    assert Transaction.objects.filter(user__isnull=False).count() == 108
    assert Customer.objects.filter(full_name__icontains="Bank").exists()
    assert Customer.objects.filter(full_name__icontains="Pay").exists()

    api_key = ApiKey.objects.get(name="demo-local")
    assert api_key.hashed_key != DEMO_API_KEY
    assert api_key.matches(DEMO_API_KEY)
    assert ApiKey.objects.filter(name__in=["support-console", "risk-ops", "customer-success"]).count() == 3


@pytest.mark.django_db
def test_seed_demo_data_is_idempotent():
    call_command("seed_demo_data")
    call_command("seed_demo_data")

    assert Customer.objects.filter(external_id__startswith="cust_demo_").count() == 12
    assert CustomerUser.objects.filter(external_id__startswith="user_demo_").count() == 36
    assert Transaction.objects.filter(external_id__startswith="txn_demo_").count() == 108
    assert FraudDecision.objects.filter(transaction__external_id__startswith="txn_demo_").count() == 108
    assert ApiKey.objects.filter(name="demo-local").count() == 1
