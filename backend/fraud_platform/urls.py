from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView

from fraud_api.dashboard import customer_dashboard, global_dashboard

urlpatterns = [
    path("", global_dashboard, name="dashboard"),
    path("dashboard/", global_dashboard, name="global-dashboard"),
    path("dashboard/customers/<uuid:customer_id>/", customer_dashboard, name="customer-dashboard"),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/v1/", include("fraud_api.urls")),
]
