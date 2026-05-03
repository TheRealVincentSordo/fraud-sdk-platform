# AGENTS.md

## Purpose

This repository is a learning and portfolio project. It demonstrates how to build a Django fraud detection API and expose it through generated SDKs with stable handwritten wrapper layers.

The implementation should favor clarity, testability, and production-shaped patterns over clever abstractions.

## Operating rules

1. Do not manually edit generated SDK files.
2. Put all custom SDK behavior in wrapper modules outside the generated folder.
3. Treat OpenAPI as the API contract.
4. Add tests with every meaningful feature.
5. Prefer boring, explicit code.
6. Write ADRs for architectural decisions.
7. Keep the MVP small but production-shaped.

## Backend stack

- Python 3.12+
- Django
- Django REST Framework
- drf-spectacular
- PostgreSQL for real deployment
- SQLite acceptable for tests
- pytest-django

## SDK stacks

- JavaScript/TypeScript: Node, npm, Jest or Vitest
- Java: Gradle or Maven, JUnit 5
- PHP: Composer, PHPUnit
- Ruby: Bundler, RSpec

## Required backend behavior

- API key authentication
- idempotency support for unsafe POST requests
- pagination for list endpoints
- normalized error response format
- request IDs
- timestamps on all persisted resources
- database constraints for uniqueness and idempotency

## Required SDK behavior

Each SDK wrapper must expose a clean public client, for example:

```text
FraudClient.createCustomer(...)
FraudClient.createTransaction(...)
FraudClient.evaluateFraud(...)
FraudClient.listRiskRules(...)
```

Each wrapper must support:

- configurable base URL
- API key auth
- configurable timeout
- retry policy
- idempotency key support
- normalized errors
- tests using mocked HTTP responses

## Testing requirements

Backend:

- model tests
- API tests
- authentication tests
- idempotency tests
- OpenAPI schema generation test

SDKs:

- auth header test
- retry test
- no retry on validation error
- idempotency header test
- error normalization test
- basic endpoint wrapper test

## Quality bar

A reviewer should be able to answer:

- What owns the API contract?
- What code is generated?
- What code is handwritten?
- How are retries safe?
- How are duplicate writes prevented?
- How are SDK changes tested?
