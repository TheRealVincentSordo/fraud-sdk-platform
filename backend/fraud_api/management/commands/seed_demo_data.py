from django.core.management.base import BaseCommand
from django.db import transaction as db_transaction
from django.utils import timezone

from fraud_api.models import ApiKey, Customer, CustomerUser, FraudDecision, RiskRule, Transaction
from fraud_api.views import evaluate_transaction


DEMO_API_KEY = "demo-local-not-a-secret-api-key"


CUSTOMERS = [
    ("cust_demo_001", "risk@northstarbank.example", "Northstar Bank"),
    ("cust_demo_002", "fraud@rivergatepay.example", "Rivergate Pay"),
    ("cust_demo_003", "ops@atlascard.example", "Atlas Card Services"),
    ("cust_demo_004", "risk@novaledger.example", "Nova Ledger Payments"),
    ("cust_demo_005", "fraud@summittrust.example", "Summit Trust Bank"),
    ("cust_demo_006", "ops@quickrail.example", "QuickRail Checkout"),
    ("cust_demo_007", "risk@harborwallet.example", "Harbor Wallet"),
    ("cust_demo_008", "fraud@pinebank.example", "Pine County Bank"),
    ("cust_demo_009", "ops@orbitmerchant.example", "Orbit Merchant Services"),
    ("cust_demo_010", "risk@copperline.example", "Copperline Credit Union"),
    ("cust_demo_011", "fraud@keystonepay.example", "Keystone Pay"),
    ("cust_demo_012", "ops@bluebridge.example", "BlueBridge Acquiring"),
]

USER_ROLES = ["Risk Analyst", "Fraud Operations Lead", "Payments Support"]

RISK_RULES = [
    {
        "name": "Demo blocked proxy IPs",
        "description": "Demo blocklist for suspicious proxy and card-testing traffic.",
        "rule_type": RiskRule.RuleType.IP_BLOCKLIST,
        "config": {"ips": ["203.0.113.10", "198.51.100.42", "192.0.2.88"]},
    },
    {
        "name": "Demo high value order threshold",
        "description": "Documents the amount threshold used by MVP fraud scoring.",
        "rule_type": RiskRule.RuleType.AMOUNT_THRESHOLD,
        "config": {"amount_cents": 100000, "risk_points": 30},
    },
    {
        "name": "Demo velocity watch",
        "description": "Documents the customer velocity rule used by MVP fraud scoring.",
        "rule_type": RiskRule.RuleType.VELOCITY,
        "config": {"transactions_per_hour": 3, "risk_points": 20},
    },
]

MERCHANTS = [
    "Corner Books",
    "Metro Grocery",
    "Headphone Hub",
    "Laptop Outlet",
    "Coffee Supply Co",
    "Camera Market",
    "Ride Share",
    "Streaming Service",
    "Pharmacy",
    "Luxury Goods",
    "Transit Pass",
    "Kitchen Store",
]

BLOCKED_IPS = ["203.0.113.10", "198.51.100.42", "192.0.2.88"]
SAFE_IPS = [None, "198.51.100.23", "192.0.2.34", "203.0.113.44"]


class Command(BaseCommand):
    help = "Seed the SQLite development database with deterministic fraud demo data."

    def handle(self, *args, **options):
        with db_transaction.atomic():
            api_key = self._seed_api_key()
            customers = self._seed_customers()
            users = self._seed_customer_users(customers)
            self._seed_risk_rules()
            transactions = self._seed_transactions(customers, users)
            decisions = self._seed_fraud_decisions(transactions)

        self.stdout.write(self.style.SUCCESS("Seeded fraud demo data."))
        self.stdout.write(f"Demo API key name: {api_key.name}")
        self.stdout.write(f"Demo API key: {DEMO_API_KEY}")
        self.stdout.write(
            f"Rows: {len(customers)} customers, {CustomerUser.objects.count()} users, {len(transactions)} transactions, "
            f"{decisions} fraud decisions, {RiskRule.objects.count()} risk rules."
        )

    def _seed_api_key(self):
        api_key, _created = ApiKey.objects.update_or_create(
            key_prefix=DEMO_API_KEY[:12],
            defaults={
                "name": "demo-local",
                "hashed_key": ApiKey.hash_key(DEMO_API_KEY),
                "is_active": True,
            },
        )
        extra_keys = [
            ("demo-support-not-a-secret-api-key", "support-console"),
            ("demo-riskops-not-a-secret-api-key", "risk-ops"),
            ("demo-success-not-a-secret-api-key", "customer-success"),
        ]
        for raw_key, name in extra_keys:
            ApiKey.objects.update_or_create(
                key_prefix=raw_key[:12],
                defaults={
                    "name": name,
                    "hashed_key": ApiKey.hash_key(raw_key),
                    "is_active": True,
                },
            )
        return api_key

    def _seed_customers(self):
        customers = {}
        for external_id, email, full_name in CUSTOMERS:
            customer, _created = Customer.objects.update_or_create(
                external_id=external_id,
                defaults={"email": email, "full_name": full_name},
            )
            customers[external_id] = customer
        return customers

    def _seed_customer_users(self, customers):
        users = {}
        for customer_external_id, _email, business_name in CUSTOMERS:
            business_slug = customer_external_id.replace("cust_", "")
            users[customer_external_id] = []
            for index, role in enumerate(USER_ROLES, start=1):
                first_name = ["Maya", "Jordan", "Elena"][index - 1]
                last_name = business_name.split()[0]
                user, _created = CustomerUser.objects.update_or_create(
                    external_id=f"user_{business_slug}_{index}",
                    defaults={
                        "customer": customers[customer_external_id],
                        "email": f"{first_name.lower()}.{business_slug}.{index}@example.com",
                        "full_name": f"{first_name} {last_name}",
                        "role": role,
                    },
                )
                users[customer_external_id].append(user)
        return users

    def _seed_risk_rules(self):
        for rule in RISK_RULES:
            risk_rule = RiskRule.objects.filter(name=rule["name"]).first()
            values = {
                "description": rule["description"],
                "is_active": True,
                "rule_type": rule["rule_type"],
                "config": rule["config"],
            }
            if risk_rule is None:
                RiskRule.objects.create(name=rule["name"], **values)
            else:
                for field, value in values.items():
                    setattr(risk_rule, field, value)
                risk_rule.save()

    def _seed_transactions(self, customers, users):
        transactions = []
        for external_id, customer_external_id, user_external_id, amount_cents, currency, merchant, ip_address, created_at in self._demo_transactions():
            transaction, _created = Transaction.objects.update_or_create(
                external_id=external_id,
                defaults={
                    "customer": customers[customer_external_id],
                    "user": CustomerUser.objects.get(external_id=user_external_id),
                    "amount_cents": amount_cents,
                    "currency": currency,
                    "merchant": merchant,
                    "ip_address": ip_address,
                    "status": Transaction.Status.PENDING,
                },
            )
            Transaction.objects.filter(id=transaction.id).update(created_at=created_at, updated_at=created_at)
            transaction.refresh_from_db()
            transactions.append(transaction)
        return transactions

    def _seed_fraud_decisions(self, transactions):
        FraudDecision.objects.filter(transaction__external_id__startswith="txn_demo_").delete()

        count = 0
        for transaction in transactions:
            score, reasons = evaluate_transaction(transaction)
            if score >= 70:
                decision = FraudDecision.Decision.DECLINE
                transaction.status = Transaction.Status.DECLINED
            elif score >= 40:
                decision = FraudDecision.Decision.REVIEW
                transaction.status = Transaction.Status.REVIEW
            else:
                decision = FraudDecision.Decision.APPROVE
                transaction.status = Transaction.Status.APPROVED
            transaction.save(update_fields=["status", "updated_at"])
            FraudDecision.objects.create(
                transaction=transaction,
                score=score,
                decision=decision,
                reasons=reasons,
            )
            FraudDecision.objects.filter(transaction=transaction).update(created_at=transaction.created_at)
            count += 1
        return count

    def _demo_transactions(self):
        start_month = add_months(first_of_month(timezone.now()), -5)
        records = []
        sequence = 1

        for month_index in range(6):
            month = add_months(start_month, month_index)
            risk_budget = max(1, 6 - month_index)
            for customer_index, customer in enumerate(CUSTOMERS):
                customer_external_id = customer[0]
                transactions_for_customer = 2 if customer_index < 6 else 1
                for offset in range(transactions_for_customer):
                    day = 2 + ((customer_index * 2 + offset * 7 + month_index) % 24)
                    created_at = month.replace(day=day, hour=9 + (offset * 3), minute=(customer_index * 4) % 60)
                    risky_slot = (customer_index + offset + month_index) % 6 < risk_budget
                    blocked_ip = risky_slot and (customer_index + offset) % 2 == 0
                    high_amount = risky_slot and (customer_index + offset) % 3 == 0
                    amount_cents = (
                        112000 + (customer_index * 9500) + (month_index * 1200)
                        if high_amount
                        else 1800 + (customer_index * 725) + (offset * 1100) + (month_index * 250)
                    )
                    ip_address = BLOCKED_IPS[(customer_index + month_index) % len(BLOCKED_IPS)] if blocked_ip else SAFE_IPS[(customer_index + offset) % len(SAFE_IPS)]
                    merchant = MERCHANTS[(customer_index + offset + month_index) % len(MERCHANTS)]
                    records.append(
                        (
                            f"txn_demo_{sequence:03d}",
                            customer_external_id,
                            users_for_customer_id(customer_external_id, customer_index + offset + month_index),
                            amount_cents,
                            "USD",
                            merchant,
                            ip_address,
                            created_at,
                        )
                    )
                    sequence += 1

        return records


def users_for_customer_id(customer_external_id, seed):
    business_slug = customer_external_id.replace("cust_", "")
    return f"user_{business_slug}_{(seed % len(USER_ROLES)) + 1}"


def first_of_month(value):
    return value.replace(day=1, hour=10, minute=0, second=0, microsecond=0)


def add_months(value, months):
    month_index = value.month - 1 + months
    year = value.year + month_index // 12
    month = month_index % 12 + 1
    return value.replace(year=year, month=month)
