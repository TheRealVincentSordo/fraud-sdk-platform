from rest_framework.routers import DefaultRouter

from fraud_api.views import CustomerUserViewSet, CustomerViewSet, FraudDecisionViewSet, RiskRuleViewSet, TransactionViewSet

router = DefaultRouter(trailing_slash=False)
router.register("customers", CustomerViewSet, basename="customer")
router.register("customer-users", CustomerUserViewSet, basename="customer-user")
router.register("transactions", TransactionViewSet, basename="transaction")
router.register("fraud-decisions", FraudDecisionViewSet, basename="fraud-decision")
router.register("risk-rules", RiskRuleViewSet, basename="risk-rule")

urlpatterns = router.urls
