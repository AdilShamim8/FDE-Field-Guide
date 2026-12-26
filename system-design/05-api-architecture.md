# API architecture across boundaries

Reviewed 2026-12-26. Every FDE deliverable is an API - between the assistant and the
customer's systems, between modules, and between the customer's operators and the
tooling. This chapter sets the design rules that keep those interfaces supportable
after the FDE leaves. Original material; vendor docs anchor terminology only.

## Contract first

An interface is a contract: a named operation, typed inputs, typed outputs, typed
errors, and documented failure semantics. The test of a contract is whether a
consumer can be written from the document alone. Three rules:

1. Validate at the boundary, trust inside. Every ingress point validates structure,
   types, and authorization before any business logic runs. Boundary models are
   versioned independently of internal models.
2. Errors are part of the contract. Define the error taxonomy: client error
   (non-retryable, fix the request), server error (retryable with backoff), and
   dependency error (retryable up to the breaker). A 500 that means "try again" is a
   contract violation.
3. Version by adding, not changing. New fields appear as optional; consumers ignore
   unknown fields. A breaking change is a new endpoint version with a dated
   deprecation window, never an in-place semantic change.

## Style selection

- REST with JSON for synchronous request/response inside the customer's estate: it
   is what their existing gateways, monitoring, and teams already speak. Use it by
   default; the FDE principle of boring technology applies.
- GraphQL only where a consumer genuinely needs client-defined projections across
   many entities, and only after measuring the query-cost controls it requires.
- gRPC where two internal services you own exchange high-volume typed messages.
- Async messages for anything the consumer can act on later; see the
   [event-driven chapter](06-event-driven-systems.md).

Synchronous APIs are promises about latency and availability; async APIs are promises
about delivery. Most enterprise integration pain is a latency promise that should have
been a delivery promise.

## Pagination, idempotency, and rate shape

- Paginate every list endpoint from day one; retrofitting pagination breaks every
   consumer at once. Prefer cursor pagination keyed on a stable ordering column for
   anything that changes while being read.
- Accept an idempotency key on every mutating endpoint. The enterprise network will
   retry your POST; the contract must define what the second attempt returns.
- Publish the rate shape: peak requests per second the endpoint accepts, burst
   behavior, and the 429 response with a Retry-After. Consumers that cannot learn
   the shape will discover it in production.

## Documentation discipline

The contract document lives with the code and is checked by tests: an endpoint whose
documented error codes are not the tested error codes is a defect. Keep an interface
changelog section per endpoint with dates, so the customer's engineers can see what
changed without diffing prose.

## Worked example: the intake contract

The reference project's ticket intake is a worked case: a POST that validates payload
structure, enforces a replay-conflict rule (identical payload returns the stored
result; different payload for the same key is a 409), and documents the error set.
See `portfolio/reference-project/src/api/server.py` for the implemented behavior and
its tests for the failure boundaries.

## Related documents

- [Domain-driven design](04-domain-driven-design.md) - what flows across these contracts
- [Enterprise integrations](../engineering/02-apis-and-integrations.md) - the client-side half of these rules
- [Reference architectures](02-reference-architectures.md) - where the contracts sit in each shape

## Further reading

- [PostgreSQL docs](https://www.postgresql.org/docs/) - keyset pagination semantics for stable cursors
- [Microsoft Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/) - API design guidance anchored in enterprise practice
