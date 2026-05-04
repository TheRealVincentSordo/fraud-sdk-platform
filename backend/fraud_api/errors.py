from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler


ERROR_CODES = {
    400: "validation_error",
    401: "authentication_failed",
    403: "permission_denied",
    404: "not_found",
    409: "conflict",
    429: "rate_limited",
    500: "internal_error",
}


def error_response(code, message, details=None, status_code=status.HTTP_400_BAD_REQUEST, request=None):
    return Response(
        {
            "error": {
                "code": code,
                "message": message,
                "details": details or {},
            },
            "request_id": getattr(request, "request_id", None),
        },
        status=status_code,
    )


def exception_handler(exc, context):
    response = drf_exception_handler(exc, context)
    if response is None:
        return None

    request = context.get("request")
    status_code = response.status_code
    if isinstance(response.data, dict) and "error" in response.data:
        response.data.setdefault("request_id", getattr(request, "request_id", None))
        return response

    details = response.data
    message = "Request validation failed" if status_code == 400 else "Request failed"
    if isinstance(details, dict) and "detail" in details:
        message = str(details["detail"])
        details = {}

    response.data = {
        "error": {
            "code": ERROR_CODES.get(status_code, "api_error"),
            "message": message,
            "details": details,
        },
        "request_id": getattr(request, "request_id", None),
    }
    return response
