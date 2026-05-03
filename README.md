# Fraud SDK Platform

A Codex-ready project for building a contract-first fraud detection API with Django, OpenAPI, generated SDKs, and handwritten wrapper layers for PHP, Java, Ruby, and JavaScript.

## Goal

Build a production-shaped fraud detection CRUD system that demonstrates:

- Django REST API design
- public API versioning
- OpenAPI as the source of truth
- SDK generation from OpenAPI
- handwritten SDK wrappers for retries, auth, idempotency, pagination, and error normalization
- tests for the Django app and each SDK
- architecture decisions that explain tradeoffs

## Project shape

```text
fraud-sdk-platform/
  backend/                 # Django + DRF API
  openapi/                 # generated and curated OpenAPI spec
  sdks/
    javascript/            # generated client + wrapper
    java/                  # generated client + wrapper
    php/                   # generated client + wrapper
    ruby/                  # generated client + wrapper
  docs/
    adr/                   # architecture decision records
    sdk-contract.md
    api-design.md
  scripts/
    generate-openapi.sh
    generate-sdks.sh
    test-all.sh
```

## Core domain

The system models a simplified fraud detection API.

Main resources:

- `customers`
- `transactions`
- `fraud-decisions`
- `risk-rules`
- `webhooks`
- `idempotency-keys`

Public API examples:

```http
POST /api/v1/customers
GET /api/v1/customers/{id}
POST /api/v1/transactions
GET /api/v1/transactions/{id}
POST /api/v1/fraud-decisions/evaluate
GET /api/v1/fraud-decisions/{id}
POST /api/v1/risk-rules
GET /api/v1/risk-rules
```

## SDK principle

Generated code is not the SDK product.

```text
OpenAPI spec
  ↓
Generated client code
  ↓
Handwritten wrapper
  ↓
Customer application
```

Generated code handles schemas and HTTP bindings.

Wrapper code handles:

- API key auth
- retries with exponential backoff and jitter
- timeout defaults
- idempotency keys for unsafe writes
- normalized SDK errors
- pagination helpers
- language-idiomatic API surface

Never manually edit generated code.

## Getting started with Codex

Use `codex/BUILD.md` as the main implementation prompt.

Recommended sequence:

1. Build the Django API and tests.
2. Generate OpenAPI from Django using `drf-spectacular`.
3. Add SDK generation using OpenAPI Generator.
4. Add handwritten wrappers for each language.
5. Add tests for each SDK.
6. Add CI that runs backend tests, spec validation, SDK generation, and wrapper tests.

## Non-goals for MVP

- real ML fraud scoring
- production payment processing
- multi-region deployment
- Kubernetes
- advanced event streaming

This project should stay focused on API contract quality, SDK maintainability, retries, idempotency, and production-shaped testing.
