# SDK Contract

## Generated layer

Generated SDK code is internal and disposable. It is regenerated from `openapi/openapi.yaml`.

Responsibilities:

- endpoint bindings
- request and response schemas
- serialization
- basic HTTP transport

## Wrapper layer

The handwritten wrapper is the customer-facing SDK.

Responsibilities:

- stable public client
- API key auth
- retries
- timeout defaults
- idempotency keys
- pagination helpers
- normalized errors

## Retry contract

Retry only transient failures:

- 408
- 429
- 500
- 502
- 503
- 504
- network timeout

Do not retry validation, auth, conflict, or not-found errors.

## Unsafe writes

Before retrying POST requests, the wrapper must provide an idempotency key. If the caller does not provide one, the wrapper may generate one.
