# Release notes

The guide's release history. A release is a tagged commit on `main` whose
tests, evals, link check, and secret scan all pass in CI.

## v3.5.0 - 2026-12-26 - The enterprise academy release

The 2026-12-26 mission turned the guide into a beginner-to-advanced
academy with runnable evidence for every layer:

- The engagement lifecycle is now copyable: eight templates cover the
  written deliverables from discovery to handover.
- Enterprise architecture gained its missing core: DDD, API contracts,
  event-driven delivery semantics, deployment shape, RAG, and model
  gateways - plus three exercises with worked solutions.
- The integrations module makes the enterprise patterns executable and
  tested: token lifecycle, pagination, idempotent sync, outbox, breaker,
  and a tool gateway enforcing the dual-key rule.
- The Meridian case study is the flagship: a synthetic but complete
  enterprise AI deployment, runnable offline, with strict grounding,
  pre-retrieval permission filtering, controlled tool execution, human
  approval design, a tamper-evident audit trail, and an evaluation
  harness that catches its own planted regressions.
- The economics layer is honest by construction: sourced inputs,
  sensitivity bands, and templates that never blend measured results with
  projections.
- Interview preparation gained the two missing competency rounds and a
  runnable mock-round simulator.
- The website tracks all 77 course lessons, computes payback live, and
  surfaces every runnable tool.

Verification at release: full local suite green (see the
[academy verification report](research/academy_recovery_2026-12-26.md)
for the baseline; CI carries the final counts), 1808+ local links with
zero failures, secret scan clean, and the site features validated in a
headless browser.

## Earlier history

Before this release the repository shipped waves of content without
tags; the git history is the record. Notable predecessors: the
interviews expansion (2026-11-29), the FDE 101 course (2026-12-11), and
the course polish series (2026-12-17).

## Production boundary (unchanged)

No release of this repository claims authenticated tenant identity,
durable multi-worker state, or a production deployment. The reference
services are deterministic teaching implementations; see
[AUDIT.md](AUDIT.md). A release tag marks tested teaching content, not
production readiness.
