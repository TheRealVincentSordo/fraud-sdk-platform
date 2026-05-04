import hashlib
import json

from rest_framework import status
from rest_framework.response import Response

from fraud_api.errors import error_response
from fraud_api.models import IdempotencyRecord


UNSAFE_METHODS = {"POST", "PATCH", "PUT", "DELETE"}


def request_hash(request):
    if hasattr(request, "_idempotency_request_hash"):
        return request._idempotency_request_hash
    body = request.body or b""
    digest = hashlib.sha256(body).hexdigest()
    request._idempotency_request_hash = digest
    return digest


def existing_idempotent_response(request):
    if request.method not in UNSAFE_METHODS:
        return None
    key = request.headers.get("Idempotency-Key")
    if not key:
        return None
    current_hash = request_hash(request)

    record = IdempotencyRecord.objects.filter(
        key=key,
        request_method=request.method,
        request_path=request.path,
    ).first()
    if record is None:
        return None

    if record.request_hash != current_hash:
        return error_response(
            "idempotency_key_reused",
            "Idempotency key was reused with a different request body.",
            status_code=status.HTTP_409_CONFLICT,
            request=request,
        )
    return Response(record.response_body, status=record.response_status)


def save_idempotent_response(request, response):
    if request.method not in UNSAFE_METHODS:
        return
    key = request.headers.get("Idempotency-Key")
    if not key or response.status_code >= 500:
        return
    if not hasattr(response, "data"):
        return

    IdempotencyRecord.objects.get_or_create(
        key=key,
        request_method=request.method,
        request_path=request.path,
        defaults={
            "request_hash": request_hash(request),
            "response_status": response.status_code,
            "response_body": json.loads(json.dumps(response.data, default=str)),
        },
    )
