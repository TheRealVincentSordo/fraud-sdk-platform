# Codex Build Prompt: Fraud SDK Platform

You are building a production-shaped learning project called `fraud-sdk-platform`.

## Objective

Create a Django CRUD application for a fraud detection system, expose public REST APIs, generate an OpenAPI specification, generate SDKs for PHP, Java, Ruby, and JavaScript, then add handwritten wrapper layers and tests for the backend and each SDK.

## Implementation constraints

- Keep generated code separate from custom wrapper code.
- Never edit generated SDK files manually.
- Make the backend small but realistic.
- Prefer explicit code over magic.
- Include tests at each stage.
- Use scripts so SDK generation is reproducible.

## Target repo structure

```text
backend/
  manage.py
  pyproject.toml
  fraud_platform/
    settings.py
    urls.py
  fraud_api/
    models.py
    serializers.py
    views.py
    urls.py
    authentication.py
    idempotency.py
    errors.py
    tests/
openapi/
  openapi.yaml
sdks/
  javascript/
    generated/
    src/
    tests/
  java/
    generated/
    src/
    tests/
  php/
    generated/
    src/
    tests/
  ruby/
    generated/
    lib/
    spec/
docs/
  adr/
  api-design.md
  sdk-contract.md
scripts/
  generate-openapi.sh
  generate-sdks.sh
  test-all.sh
```

## Backend domain model

Create these Django models.

### ApiKey

Fields:

- `id`: UUID primary key
- `name`: string
- `key_prefix`: string
- `hashed_key`: string
- `is_active`: boolean
- `created_at`: datetime

Use simple API key authentication for MVP.

Incoming requests use:

```http
Authorization: Bearer <api_key>
```

Hash the key in storage. Never store raw API keys.

### Customer

Fields:

- `id`: UUID primary key
- `external_id`: string, unique
- `email`: nullable string
- `full_name`: nullable string
- `created_at`: datetime
- `updated_at`: datetime

### Transaction

Fields:

- `id`: UUID primary key
- `external_id`: string, unique
- `customer`: foreign key
- `amount_cents`: integer
- `currency`: string, default `USD`
- `merchant`: string
- `ip_address`: nullable string
- `status`: enum `pending`, `approved`, `declined`, `review`
- `created_at`: datetime
- `updated_at`: datetime

### FraudDecision

Fields:

- `id`: UUID primary key
- `transaction`: foreign key
- `score`: integer 0-100
- `decision`: enum `approve`, `decline`, `review`
- `reasons`: JSON list
- `created_at`: datetime

### RiskRule

Fields:

- `id`: UUID primary key
- `name`: string
- `description`: text
- `is_active`: boolean
- `rule_type`: enum `amount_threshold`, `ip_blocklist`, `velocity`
- `config`: JSON
- `created_at`: datetime
- `updated_at`: datetime

### IdempotencyRecord

Fields:

- `id`: UUID primary key
- `key`: string
- `request_method`: string
- `request_path`: string
- `request_hash`: string
- `response_status`: integer
- `response_body`: JSON
- `created_at`: datetime

Add unique constraint:

```text
key + request_method + request_path
```

## API endpoints

Create `/api/v1/` endpoints:

```http
POST   /api/v1/customers
GET    /api/v1/customers
GET    /api/v1/customers/{id}
PATCH  /api/v1/customers/{id}

POST   /api/v1/transactions
GET    /api/v1/transactions
GET    /api/v1/transactions/{id}
PATCH  /api/v1/transactions/{id}

POST   /api/v1/fraud-decisions/evaluate
GET    /api/v1/fraud-decisions/{id}
GET    /api/v1/fraud-decisions

POST   /api/v1/risk-rules
GET    /api/v1/risk-rules
GET    /api/v1/risk-rules/{id}
PATCH  /api/v1/risk-rules/{id}
```

## Fraud evaluation behavior

For MVP, implement deterministic rule-based scoring:

- amount over 100000 cents adds 30 risk points
- missing customer email adds 10 risk points
- suspicious IP from a configured blocklist rule adds 40 points
- more than 3 transactions for same customer in last hour adds 20 points

Decision:

- score >= 70: `decline`
- score >= 40: `review`
- else: `approve`

Create a `FraudDecision` and update the transaction status.

## Idempotency behavior

For unsafe write endpoints, support:

```http
Idempotency-Key: <unique-key>
```

If the same key, method, path, and request hash are seen again, return the stored response.

If the same key is reused with a different request body, return `409 Conflict`.

This must be tested.

## Error response format

Use a consistent format:

```json
{
  "error": {
    "code": "validation_error",
    "message": "Request validation failed",
    "details": {}
  },
  "request_id": "..."
}
```

## OpenAPI

Use `drf-spectacular`.

Add scripts:

```bash
scripts/generate-openapi.sh
```

It should output:

```text
openapi/openapi.yaml
```

The OpenAPI spec must include:

- auth scheme
- endpoint tags
- request/response schemas
- error schemas
- examples where useful

## SDK generation

Use OpenAPI Generator CLI.

Add:

```bash
scripts/generate-sdks.sh
```

Generate into:

```text
sdks/javascript/generated
sdks/java/generated
sdks/php/generated
sdks/ruby/generated
```

Recommended generators:

- JavaScript/TypeScript: `typescript-fetch`
- Java: `java`
- PHP: `php`
- Ruby: `ruby`

## SDK wrapper design

Each SDK should expose a stable wrapper client outside the generated folder.

### JavaScript

```ts
const client = new FraudClient({
  apiKey: "...",
  baseUrl: "http://localhost:8000",
  timeoutMs: 5000,
  retries: 3,
});

await client.createCustomer({ externalId: "cust_123", email: "a@example.com" });
await client.createTransaction(...);
await client.evaluateFraud({ transactionId: "..." });
```

### Java

```java
FraudClient client = FraudClient.builder()
    .apiKey("...")
    .baseUrl("http://localhost:8000")
    .timeout(Duration.ofSeconds(5))
    .maxRetries(3)
    .build();
```

### PHP

```php
$client = new FraudClient(
    apiKey: '...',
    baseUrl: 'http://localhost:8000',
    timeoutSeconds: 5,
    maxRetries: 3
);
```

### Ruby

```ruby
client = Fraud::Client.new(
  api_key: "...",
  base_url: "http://localhost:8000",
  timeout_seconds: 5,
  max_retries: 3
)
```

## Retry rules

Implement in wrappers, not generated code.

Retry:

- 408
- 429
- 500
- 502
- 503
- 504
- network timeout

Do not retry:

- 400
- 401
- 403
- 404
- 409
- 422

Use exponential backoff with jitter.

Unsafe POST requests must include an idempotency key before retrying. The wrapper may generate one automatically if caller does not provide it.

## SDK error normalization

Each wrapper should expose errors like:

```text
FraudApiError
  statusCode
  code
  message
  details
  requestId
```

## Tests

### Backend tests

Use pytest.

Required tests:

- create customer
- list customers
- create transaction
- evaluate fraud decision
- auth required
- invalid API key rejected
- idempotent POST returns same response
- reused idempotency key with different payload returns 409
- risk rule changes decision score
- OpenAPI spec generation succeeds

### JavaScript SDK tests

Use Jest or Vitest.

Required tests:

- adds authorization header
- retries 503 then succeeds
- does not retry 400
- adds idempotency key for POST
- normalizes API error

### Java SDK tests

Use JUnit 5 and a mock HTTP server.

Required tests:

- adds authorization header
- retries 503 then succeeds
- does not retry 400
- adds idempotency key for POST
- normalizes API error

### PHP SDK tests

Use PHPUnit and mocked HTTP client.

Required tests:

- adds authorization header
- retries 503 then succeeds
- does not retry 400
- adds idempotency key for POST
- normalizes API error

### Ruby SDK tests

Use RSpec and WebMock.

Required tests:

- adds authorization header
- retries 503 then succeeds
- does not retry 400
- adds idempotency key for POST
- normalizes API error

## Documentation

Create these docs:

```text
docs/api-design.md
docs/sdk-contract.md
docs/adr/0001-openapi-as-source-of-truth.md
docs/adr/0002-generated-code-is-internal.md
docs/adr/0003-wrapper-owned-retry-policy.md
docs/adr/0004-idempotency-for-unsafe-retries.md
```

## Acceptance criteria

The project is complete when:

1. Django API tests pass.
2. OpenAPI spec can be generated.
3. SDKs can be generated reproducibly.
4. Each SDK has a handwritten wrapper layer.
5. Each SDK has tests for auth, retries, idempotency, and error normalization.
6. Docs explain the architecture and tradeoffs.
7. The generated SDK code can be deleted and regenerated without losing wrapper behavior.
