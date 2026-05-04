from rest_framework import serializers

from fraud_api.models import Customer, CustomerUser, FraudDecision, RiskRule, Transaction


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ["id", "external_id", "email", "full_name", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]


class CustomerUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerUser
        fields = ["id", "customer", "external_id", "email", "full_name", "role", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = [
            "id",
            "external_id",
            "customer",
            "user",
            "amount_cents",
            "currency",
            "merchant",
            "ip_address",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class FraudDecisionSerializer(serializers.ModelSerializer):
    class Meta:
        model = FraudDecision
        fields = ["id", "transaction", "score", "decision", "reasons", "created_at"]
        read_only_fields = ["id", "score", "decision", "reasons", "created_at"]


class FraudEvaluationSerializer(serializers.Serializer):
    transaction_id = serializers.UUIDField()


class RiskRuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = RiskRule
        fields = ["id", "name", "description", "is_active", "rule_type", "config", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]
