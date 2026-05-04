from __future__ import annotations

import json
import random
import time
import uuid
from dataclasses import dataclass
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


RETRYABLE_STATUS_CODES = {408, 429, 500, 502, 503, 504}


class FraudApiError(RuntimeError):
    def __init__(
        self,
        *,
        status_code: int | None,
        code: str,
        message: str,
        details: dict[str, Any] | None = None,
        request_id: str | None = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.code = code
        self.details = details or {}
        self.request_id = request_id


@dataclass(frozen=True)
class TransportResponse:
    status_code: int
    body: dict[str, Any] | list[Any] | None
    headers: dict[str, str]


Transport = Callable[[str, str, dict[str, str], dict[str, Any] | None, float], TransportResponse]
Sleeper = Callable[[float], None]


class FraudClient:
    def __init__(
        self,
        *,
        api_key: str,
        base_url: str,
        timeout_seconds: float = 5.0,
        max_retries: int = 3,
        transport: Transport | None = None,
        sleeper: Sleeper | None = None,
    ) -> None:
        if not api_key:
            raise ValueError("api_key is required")
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        self.transport = transport or self._urlopen_transport
        self.sleeper = sleeper or time.sleep

    def create_customer(self, payload: dict[str, Any], *, idempotency_key: str | None = None) -> Any:
        return self.request("POST", "/api/v1/customers", payload, idempotency_key=idempotency_key)

    def create_customer_user(self, payload: dict[str, Any], *, idempotency_key: str | None = None) -> Any:
        return self.request("POST", "/api/v1/customer-users", payload, idempotency_key=idempotency_key)

    def create_transaction(self, payload: dict[str, Any], *, idempotency_key: str | None = None) -> Any:
        return self.request("POST", "/api/v1/transactions", payload, idempotency_key=idempotency_key)

    def evaluate_fraud(self, payload: dict[str, Any], *, idempotency_key: str | None = None) -> Any:
        return self.request("POST", "/api/v1/fraud-decisions/evaluate", payload, idempotency_key=idempotency_key)

    def list_risk_rules(self) -> Any:
        return self.request("GET", "/api/v1/risk-rules")

    def request(
        self,
        method: str,
        path: str,
        payload: dict[str, Any] | None = None,
        *,
        idempotency_key: str | None = None,
    ) -> Any:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Accept": "application/json",
        }
        if payload is not None:
            headers["Content-Type"] = "application/json"
        if method == "POST":
            headers["Idempotency-Key"] = idempotency_key or str(uuid.uuid4())

        last_error: Exception | None = None
        for attempt in range(self.max_retries + 1):
            try:
                response = self.transport(method, f"{self.base_url}{path}", headers, payload, self.timeout_seconds)
                if 200 <= response.status_code < 300:
                    return response.body
                if response.status_code not in RETRYABLE_STATUS_CODES or attempt == self.max_retries:
                    raise normalize_error(response)
            except FraudApiError:
                raise
            except (TimeoutError, URLError, OSError) as error:
                last_error = error
                if attempt == self.max_retries:
                    raise FraudApiError(
                        status_code=None,
                        code="network_error",
                        message=str(error),
                        details={},
                        request_id=None,
                    ) from error
            self.sleeper(backoff_seconds(attempt))

        raise RuntimeError("unreachable retry state") from last_error

    def _urlopen_transport(
        self,
        method: str,
        url: str,
        headers: dict[str, str],
        payload: dict[str, Any] | None,
        timeout_seconds: float,
    ) -> TransportResponse:
        body = None if payload is None else json.dumps(payload).encode("utf-8")
        request = Request(url, data=body, headers=headers, method=method)
        try:
            with urlopen(request, timeout=timeout_seconds) as response:
                return TransportResponse(
                    status_code=response.status,
                    body=parse_body(response.read()),
                    headers=dict(response.headers.items()),
                )
        except HTTPError as error:
            return TransportResponse(
                status_code=error.code,
                body=parse_body(error.read()),
                headers=dict(error.headers.items()),
            )


def normalize_error(response: TransportResponse) -> FraudApiError:
    body = response.body if isinstance(response.body, dict) else {}
    error = body.get("error", {})
    return FraudApiError(
        status_code=response.status_code,
        code=error.get("code", "api_error"),
        message=error.get("message", "Request failed"),
        details=error.get("details", {}),
        request_id=body.get("request_id") or response.headers.get("X-Request-ID") or response.headers.get("x-request-id"),
    )


def parse_body(raw_body: bytes) -> Any:
    if not raw_body:
        return None
    return json.loads(raw_body.decode("utf-8"))


def backoff_seconds(attempt: int) -> float:
    return min(1.0, 0.1 * (2**attempt)) + random.uniform(0, 0.025)
