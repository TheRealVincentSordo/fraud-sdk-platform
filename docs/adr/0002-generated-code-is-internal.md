# ADR 0002: Generated Code Is Internal

## Status

Accepted

## Context

Generated code is useful but often awkward, unstable, or non-idiomatic for customers.

## Decision

Customers use handwritten wrapper clients. Generated clients remain internal implementation details.

## Consequences

- Generated code can be deleted and regenerated.
- Customer-facing APIs remain stable.
- Wrapper tests become critical.
