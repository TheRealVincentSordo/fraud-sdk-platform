# API Design

The API is intentionally small but production-shaped. It models customers, transactions, fraud decisions, and risk rules.

## Design principles

- Public APIs are versioned under `/api/v1`.
- All public write endpoints require authentication.
- Unsafe writes support idempotency keys.
- Errors use one normalized response envelope.
- List endpoints are paginated.
- OpenAPI is generated from the Django implementation and reviewed as the public contract.

## Important production concepts

### Idempotency

Retries are only safe when duplicate writes cannot create duplicate business effects. The API supports `Idempotency-Key` on unsafe POST requests.

### Request IDs

Each response should include a request ID so SDK errors can expose traceable failure context.

### Error normalization

SDKs should not leak framework-specific error shapes to customers. The backend uses a normalized error format and SDKs map it into language-native exception types.
