# ADR 0003: Wrapper-Owned Retry Policy

## Status

Accepted

## Context

Retry behavior is product behavior. It requires business-aware rules around status codes, timeouts, and idempotency.

## Decision

Retry logic belongs in the handwritten SDK wrappers, not the generated clients.

## Consequences

- Retry behavior is consistent across SDKs.
- Generated clients stay disposable.
- Each SDK must test retry behavior independently.
