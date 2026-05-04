# Fraud SDK Platform

A contract-first fraud detection API with a Django backend, generated OpenAPI clients, and handwritten SDK wrapper layers for JavaScript, Java, PHP, Python, and Ruby.

## Architecture

OpenAPI owns the public API contract. Generated SDK code lives only in each `sdks/*/generated` directory and can be deleted and regenerated. Customer-facing behavior such as auth, timeout defaults, retries, idempotency keys, and normalized errors lives in handwritten wrapper modules outside `generated`.

## Backend Setup

```bash
cd backend
python3 -m venv .venv
.venv/bin/python -m pip install -e .
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_demo_data
.venv/bin/python manage.py runserver 8000
```

The seed command creates `backend/db.sqlite3` with demo customers, transactions, risk rules, fraud decisions, and a reusable local API key:

```text
demo-local-not-a-secret-api-key
```

It is safe to run the command repeatedly; it updates the demo records instead of duplicating them.

The seeded demo data includes 12 business customers, 36 customer users, 4 API users, 108 transactions, and 108 fraud decisions spread across the last six months. The customers are banks and payment systems, and every seeded transaction belongs to a user at one of those businesses. Earlier months intentionally contain more risky transactions so the dashboard can show fraud reduction over time.

Open the dashboard after starting Django:

```text
http://localhost:8000/dashboard/
```

Customer-specific dashboards are linked from the customer selector in the top navigation.

Create an API key in a Django shell:

```bash
cd backend
.venv/bin/python manage.py shell
```

```python
from fraud_api.models import ApiKey
api_key, raw_key = ApiKey.create_key("local")
print(raw_key)
```

Use the key as:

```http
Authorization: Bearer <raw_key>
```

## Backend Tests

```bash
cd backend
.venv/bin/python -m pytest
```

## OpenAPI

Generate the contract from Django:

```bash
scripts/generate-openapi.sh
```

Output:

```text
openapi/openapi.yaml
```

## SDK Generation

Generated SDK clients are committed to the repository so reviewers can inspect the contract-generated layer alongside the handwritten wrappers. They are still disposable: delete any `sdks/*/generated` directory and regenerate it from OpenAPI with:

```bash
scripts/generate-sdks.sh
```

The script uses `openapi-generator-cli` when installed, otherwise it falls back to:

```bash
npx @openapitools/openapi-generator-cli
```

Generated output:

```text
sdks/javascript/generated
sdks/java/generated
sdks/php/generated
sdks/python/generated
sdks/ruby/generated
```

Do not manually edit files under `generated`.

## SDK Wrapper Tests

JavaScript:

```bash
cd sdks/javascript
npm test
```

Java:

```bash
cd sdks/java
./gradlew test
```

This repo includes a small `gradlew` test shim that uses the JDK directly because Gradle is not required for the MVP wrapper tests.

PHP:

```bash
cd sdks/php
composer install
composer test
```

Python:

```bash
cd sdks/python
../../backend/.venv/bin/python -m pytest
```

Ruby:

```bash
cd sdks/ruby
bundle install
bundle exec rspec
```

All available checks:

```bash
scripts/test-all.sh
```

## Implemented API

```http
POST   /api/v1/customers
GET    /api/v1/customers
GET    /api/v1/customers/{id}
PATCH  /api/v1/customers/{id}
POST   /api/v1/customer-users
GET    /api/v1/customer-users
GET    /api/v1/customer-users/{id}
PATCH  /api/v1/customer-users/{id}
POST   /api/v1/transactions
GET    /api/v1/transactions
GET    /api/v1/transactions/{id}
PATCH  /api/v1/transactions/{id}
POST   /api/v1/fraud-decisions/evaluate
GET    /api/v1/fraud-decisions
GET    /api/v1/fraud-decisions/{id}
POST   /api/v1/risk-rules
GET    /api/v1/risk-rules
GET    /api/v1/risk-rules/{id}
PATCH  /api/v1/risk-rules/{id}
```

Fraud scoring is deterministic for the MVP: high amount, missing customer email, blocklisted IPs, and customer velocity add risk points. Unsafe writes support `Idempotency-Key`; reusing the same key with a different body returns `409`.
