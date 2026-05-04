import hashlib
import secrets
import uuid

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class ApiKey(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=120)
    key_prefix = models.CharField(max_length=12, db_index=True)
    hashed_key = models.CharField(max_length=64)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @staticmethod
    def hash_key(raw_key):
        return hashlib.sha256(raw_key.encode("utf-8")).hexdigest()

    @classmethod
    def create_key(cls, name):
        raw_key = f"fsk_{secrets.token_urlsafe(32)}"
        api_key = cls.objects.create(
            name=name,
            key_prefix=raw_key[:12],
            hashed_key=cls.hash_key(raw_key),
        )
        return api_key, raw_key

    def matches(self, raw_key):
        return secrets.compare_digest(self.hashed_key, self.hash_key(raw_key))


class Customer(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    external_id = models.CharField(max_length=120, unique=True)
    email = models.EmailField(null=True, blank=True)
    full_name = models.CharField(max_length=200, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class CustomerUser(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="users")
    external_id = models.CharField(max_length=120, unique=True)
    email = models.EmailField()
    full_name = models.CharField(max_length=200)
    role = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Transaction(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        DECLINED = "declined", "Declined"
        REVIEW = "review", "Review"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    external_id = models.CharField(max_length=120, unique=True)
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name="transactions")
    user = models.ForeignKey(CustomerUser, on_delete=models.PROTECT, related_name="transactions", null=True, blank=True)
    amount_cents = models.PositiveIntegerField()
    currency = models.CharField(max_length=3, default="USD")
    merchant = models.CharField(max_length=200)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class FraudDecision(models.Model):
    class Decision(models.TextChoices):
        APPROVE = "approve", "Approve"
        DECLINE = "decline", "Decline"
        REVIEW = "review", "Review"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    transaction = models.ForeignKey(Transaction, on_delete=models.PROTECT, related_name="fraud_decisions")
    score = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    decision = models.CharField(max_length=20, choices=Decision.choices)
    reasons = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)


class RiskRule(models.Model):
    class RuleType(models.TextChoices):
        AMOUNT_THRESHOLD = "amount_threshold", "Amount threshold"
        IP_BLOCKLIST = "ip_blocklist", "IP blocklist"
        VELOCITY = "velocity", "Velocity"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    rule_type = models.CharField(max_length=30, choices=RuleType.choices)
    config = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class IdempotencyRecord(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    key = models.CharField(max_length=255)
    request_method = models.CharField(max_length=10)
    request_path = models.CharField(max_length=512)
    request_hash = models.CharField(max_length=64)
    response_status = models.IntegerField()
    response_body = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["key", "request_method", "request_path"],
                name="unique_idempotency_key_method_path",
            )
        ]
