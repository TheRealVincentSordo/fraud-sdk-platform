# ADR 0004: Idempotency for Unsafe Retries

## Status

Accepted

## Context

Retried POST requests can create duplicate business operations when the client does not know whether the first request succeeded.

## Decision

Unsafe POST endpoints support `Idempotency-Key`. SDK wrappers must attach a key before retrying unsafe writes.

## Consequences

- Duplicate writes are prevented.
- Request bodies must be hashed so conflicting key reuse can return 409.
- Idempotency storage needs retention rules in a real production system.
