from collections import defaultdict

from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from fraud_api.models import ApiKey, Customer, CustomerUser, FraudDecision, RiskRule, Transaction


def global_dashboard(request):
    transactions = list(Transaction.objects.select_related("customer", "user").order_by("created_at"))
    customers = list(Customer.objects.order_by("full_name", "external_id"))
    context = {
        "scope": "global",
        "title": "Fraud Operations Dashboard",
        "subtitle": "Global fraud performance across all customers.",
        "customers": customer_rows(customers),
        "selected_customer": None,
        "customer_options": customers,
        "metrics": metrics(transactions),
        "monthly": monthly_rows(transactions),
        "decision_mix": decision_mix(transactions),
        "recent_transactions": recent_transactions(transactions),
        "recent_decisions": recent_decisions(),
        "customer_users": customer_user_rows(),
        "api_users": api_user_rows(),
        "risk_rules": RiskRule.objects.order_by("name"),
    }
    return render(request, "fraud_api/dashboard.html", context)


def customer_dashboard(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    transactions = list(Transaction.objects.filter(customer=customer).select_related("customer", "user").order_by("created_at"))
    context = {
        "scope": "customer",
        "title": customer.full_name or customer.external_id,
        "subtitle": f"Customer-specific fraud performance for {customer.external_id}.",
        "customers": customer_rows(Customer.objects.order_by("full_name", "external_id")),
        "selected_customer": customer,
        "customer_options": Customer.objects.order_by("full_name", "external_id"),
        "metrics": metrics(transactions),
        "monthly": monthly_rows(transactions),
        "decision_mix": decision_mix(transactions),
        "recent_transactions": recent_transactions(transactions),
        "recent_decisions": recent_decisions(customer),
        "customer_users": customer_user_rows(customer),
        "api_users": api_user_rows(),
        "risk_rules": RiskRule.objects.order_by("name"),
    }
    return render(request, "fraud_api/dashboard.html", context)


def metrics(transactions):
    total = len(transactions)
    declined = count_status(transactions, Transaction.Status.DECLINED)
    review = count_status(transactions, Transaction.Status.REVIEW)
    approved = count_status(transactions, Transaction.Status.APPROVED)
    total_amount = sum(txn.amount_cents for txn in transactions)
    blocked_amount = sum(txn.amount_cents for txn in transactions if txn.status == Transaction.Status.DECLINED)
    monthly = monthly_rows(transactions)
    first_rate = average_rate(monthly[:2])
    latest_rate = average_rate(monthly[-2:])
    reduction = max(0, first_rate - latest_rate)

    return [
        {"label": "Customers", "value": Customer.objects.count(), "note": "active profiles", "tone": "blue"},
        {"label": "Users", "value": CustomerUser.objects.count(), "note": "business users monitored", "tone": "green"},
        {"label": "Transactions", "value": total, "note": money(total_amount), "tone": "violet"},
        {"label": "Fraud decisions", "value": FraudDecision.objects.count(), "note": f"{approved} approved / {review} review / {declined} declined", "tone": "amber"},
        {"label": "Fraud rate", "value": percent(declined, total), "note": "declined transactions", "tone": "red"},
        {"label": "Fraud reduction", "value": f"{reduction:.1f} pts", "note": "first 2 months vs latest 2", "tone": "green"},
        {"label": "Blocked value", "value": money(blocked_amount), "note": "declined transaction value", "tone": "red"},
    ]


def monthly_rows(transactions):
    buckets = defaultdict(list)
    for txn in transactions:
        buckets[txn.created_at.strftime("%Y-%m")].append(txn)

    rows = []
    for label in sorted(buckets):
        txns = buckets[label]
        total = len(txns)
        declined = count_status(txns, Transaction.Status.DECLINED)
        review = count_status(txns, Transaction.Status.REVIEW)
        approved = count_status(txns, Transaction.Status.APPROVED)
        rows.append(
            {
                "label": label,
                "total": total,
                "approved": approved,
                "review": review,
                "declined": declined,
                "fraud_rate": percent(declined, total),
                "fraud_rate_value": (declined / total * 100) if total else 0,
                "volume": money(sum(txn.amount_cents for txn in txns)),
                "blocked": money(sum(txn.amount_cents for txn in txns if txn.status == Transaction.Status.DECLINED)),
            }
        )
    return rows


def decision_mix(transactions):
    total = len(transactions)
    statuses = [
        ("Approved", Transaction.Status.APPROVED, "approved"),
        ("Review", Transaction.Status.REVIEW, "review"),
        ("Declined", Transaction.Status.DECLINED, "declined"),
        ("Pending", Transaction.Status.PENDING, "pending"),
    ]
    return [
        {
            "label": label,
            "count": count_status(transactions, status),
            "share": percent(count_status(transactions, status), total),
            "share_value": (count_status(transactions, status) / total * 100) if total else 0,
            "class": css_class,
        }
        for label, status, css_class in statuses
    ]


def customer_rows(customers):
    rows = []
    for customer in customers:
        txns = list(customer.transactions.all())
        total = len(txns)
        declined = count_status(txns, Transaction.Status.DECLINED)
        rows.append(
            {
                "customer": customer,
                "name": customer.full_name or customer.external_id,
                "external_id": customer.external_id,
                "users": customer.users.count(),
                "transactions": total,
                "fraud_rate": percent(declined, total),
                "volume": money(sum(txn.amount_cents for txn in txns)),
                "url": reverse("customer-dashboard", args=[customer.id]),
            }
        )
    return rows


def recent_transactions(transactions):
    return [
        {
            "external_id": txn.external_id,
            "customer": txn.customer.full_name or txn.customer.external_id,
            "user": txn.user.full_name if txn.user else "Unassigned",
            "merchant": txn.merchant,
            "amount": money(txn.amount_cents),
            "status": txn.status,
            "created_at": txn.created_at.strftime("%b %-d, %Y"),
        }
        for txn in sorted(transactions, key=lambda item: item.created_at, reverse=True)[:10]
    ]


def recent_decisions(customer=None):
    queryset = FraudDecision.objects.select_related("transaction", "transaction__customer", "transaction__user").order_by("-created_at")
    if customer is not None:
        queryset = queryset.filter(transaction__customer=customer)
    return [
        {
            "decision": decision.decision,
            "score": decision.score,
            "transaction": decision.transaction.external_id,
            "customer": decision.transaction.customer.full_name or decision.transaction.customer.external_id,
            "user": decision.transaction.user.full_name if decision.transaction.user else "Unassigned",
            "reasons": ", ".join(decision.reasons) or "low_risk",
            "created_at": decision.created_at.strftime("%b %-d, %Y"),
        }
        for decision in queryset[:10]
    ]


def customer_user_rows(customer=None):
    queryset = CustomerUser.objects.select_related("customer").order_by("customer__full_name", "full_name")
    if customer is not None:
        queryset = queryset.filter(customer=customer)

    rows = []
    for user in queryset:
        txns = list(user.transactions.all())
        total = len(txns)
        declined = count_status(txns, Transaction.Status.DECLINED)
        rows.append(
            {
                "name": user.full_name,
                "email": user.email,
                "role": user.role,
                "customer": user.customer.full_name or user.customer.external_id,
                "transactions": total,
                "fraud_rate": percent(declined, total),
            }
        )
    return rows


def api_user_rows():
    return [
        {
            "name": api_key.name,
            "prefix": api_key.key_prefix,
            "active": api_key.is_active,
            "created_at": api_key.created_at.strftime("%b %-d, %Y"),
        }
        for api_key in ApiKey.objects.order_by("name")
    ]


def count_status(transactions, status):
    return sum(1 for txn in transactions if txn.status == status)


def average_rate(rows):
    if not rows:
        return 0
    return sum(row["fraud_rate_value"] for row in rows) / len(rows)


def percent(numerator, denominator):
    if not denominator:
        return "0.0%"
    return f"{numerator / denominator * 100:.1f}%"


def money(cents):
    return f"${cents / 100:,.2f}"
