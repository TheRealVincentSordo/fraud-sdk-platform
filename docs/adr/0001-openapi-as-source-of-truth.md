# ADR 0001: OpenAPI as Source of Truth

## Status

Accepted

## Context

Manually maintained SDKs across multiple languages become fragile when original authors leave or language expertise is uneven across the team.

## Decision

Use OpenAPI as the public API contract and generate low-level SDK clients from it.

## Consequences

- Endpoint and schema drift are reduced.
- SDK generation becomes repeatable.
- The OpenAPI spec must be reviewed with the same seriousness as application code.
