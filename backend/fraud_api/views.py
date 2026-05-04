from datetime import timedelta

from django.utils import timezone
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from fraud_api.errors import error_response
from fraud_api.idempotency import existing_idempotent_response, save_idempotent_response
from fraud_api.models import Customer, CustomerUser, FraudDecision, RiskRule, Transaction
from fraud_api.serializers import (
    CustomerSerializer,
    CustomerUserSerializer,
    FraudDecisionSerializer,
    FraudEvaluationSerializer,
    RiskRuleSerializer,
    TransactionSerializer,
)


class IdempotentViewSetMixin:
    def initial(self, request, *args, **kwargs):
        super().initial(request, *args, **kwargs)
        self._idempotent_response = existing_idempotent_response(request)

    def dispatch(self, request, *args, **kwargs):
        response = super().dispatch(request, *args, **kwargs)
        if hasattr(self, "request") and getattr(self, "_idempotent_response", None) is None:
            save_idempotent_response(self.request, response)
        return response

    def create(self, request, *args, **kwargs):
        if self._idempotent_response is not None:
            return self._idempotent_response
        return super().create(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        if self._idempotent_response is not None:
            return self._idempotent_response
        return super().partial_update(request, *args, **kwargs)


@extend_schema_view(
    list=extend_schema(tags=["customers"]),
    create=extend_schema(tags=["customers"]),
    retrieve=extend_schema(tags=["customers"]),
    partial_update=extend_schema(tags=["customers"]),
)
class CustomerViewSet(IdempotentViewSetMixin, mixins.CreateModelMixin, mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.UpdateModelMixin, viewsets.GenericViewSet):
    queryset = Customer.objects.order_by("-created_at")
    serializer_class = CustomerSerializer
    http_method_names = ["get", "post", "patch", "head", "options"]


@extend_schema_view(
    list=extend_schema(tags=["customer-users"]),
    create=extend_schema(tags=["customer-users"]),
    retrieve=extend_schema(tags=["customer-users"]),
    partial_update=extend_schema(tags=["customer-users"]),
)
class CustomerUserViewSet(IdempotentViewSetMixin, mixins.CreateModelMixin, mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.UpdateModelMixin, viewsets.GenericViewSet):
    queryset = CustomerUser.objects.select_related("customer").order_by("full_name")
    serializer_class = CustomerUserSerializer
    http_method_names = ["get", "post", "patch", "head", "options"]


@extend_schema_view(
    list=extend_schema(tags=["transactions"]),
    create=extend_schema(tags=["transactions"]),
    retrieve=extend_schema(tags=["transactions"]),
    partial_update=extend_schema(tags=["transactions"]),
)
class TransactionViewSet(IdempotentViewSetMixin, mixins.CreateModelMixin, mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.UpdateModelMixin, viewsets.GenericViewSet):
    queryset = Transaction.objects.select_related("customer", "user").order_by("-created_at")
    serializer_class = TransactionSerializer
    http_method_names = ["get", "post", "patch", "head", "options"]


@extend_schema_view(
    list=extend_schema(tags=["fraud-decisions"]),
    retrieve=extend_schema(tags=["fraud-decisions"]),
)
class FraudDecisionViewSet(IdempotentViewSetMixin, mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = FraudDecision.objects.select_related("transaction").order_by("-created_at")
    serializer_class = FraudDecisionSerializer

    @extend_schema(
        tags=["fraud-decisions"],
        request=FraudEvaluationSerializer,
        responses={201: FraudDecisionSerializer},
    )
    @action(detail=False, methods=["post"], url_path="evaluate")
    def evaluate(self, request):
        if self._idempotent_response is not None:
            return self._idempotent_response

        serializer = FraudEvaluationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        transaction = Transaction.objects.select_related("customer").filter(id=serializer.validated_data["transaction_id"]).first()
        if transaction is None:
            return error_response("not_found", "Transaction not found.", status_code=status.HTTP_404_NOT_FOUND, request=request)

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

        fraud_decision = FraudDecision.objects.create(
            transaction=transaction,
            score=score,
            decision=decision,
            reasons=reasons,
        )
        return Response(FraudDecisionSerializer(fraud_decision).data, status=status.HTTP_201_CREATED)


@extend_schema_view(
    list=extend_schema(tags=["risk-rules"]),
    create=extend_schema(tags=["risk-rules"]),
    retrieve=extend_schema(tags=["risk-rules"]),
    partial_update=extend_schema(tags=["risk-rules"]),
)
class RiskRuleViewSet(IdempotentViewSetMixin, mixins.CreateModelMixin, mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.UpdateModelMixin, viewsets.GenericViewSet):
    queryset = RiskRule.objects.order_by("-created_at")
    serializer_class = RiskRuleSerializer
    http_method_names = ["get", "post", "patch", "head", "options"]


def evaluate_transaction(transaction):
    score = 0
    reasons = []

    if transaction.amount_cents > 100000:
        score += 30
        reasons.append("amount_over_100000_cents")

    if not transaction.customer.email:
        score += 10
        reasons.append("missing_customer_email")

    blocked_ips = set()
    for rule in RiskRule.objects.filter(is_active=True, rule_type=RiskRule.RuleType.IP_BLOCKLIST):
        blocked_ips.update(rule.config.get("ips", []))
    if transaction.ip_address and transaction.ip_address in blocked_ips:
        score += 40
        reasons.append("ip_blocklisted")

    one_hour_ago = timezone.now() - timedelta(hours=1)
    recent_count = Transaction.objects.filter(customer=transaction.customer, created_at__gte=one_hour_ago).count()
    if recent_count > 3:
        score += 20
        reasons.append("customer_velocity_over_3_per_hour")

    return min(score, 100), reasons
