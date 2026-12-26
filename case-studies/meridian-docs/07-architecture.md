# Solution architecture - Meridian assistant

Reviewed 2026-12-26. Synthetic scenario. The implemented shape follows
the [RAG architecture chapter](../../system-design/08-rag-architecture.md) and
the [modular monolith default](../../system-design/07-modular-monolith-vs-microservices.md).

## Shape and rationale

One process, one modular monolith, five modules with one-way dependencies:

```
            +---------------------- assistant.py ----------------------+
            |   ask(caller, query) -> grounded, cited answer           |
            +----+-------------------+-------------------+-------------+
                 |                   |                   |
        scope_resolver.py     knowledge_index.py     audit_log.py
        (the permission      (token-overlap        (hash-chained,
         boundary)            retrieval)            write-time redaction)
                 |                   |
        synthetic_data.py  <---------+   (corpus: documents, customers, shipments)
```

- Modular monolith because: one team, one tenant, one deployment pipeline the
  customer already runs. Extraction trigger recorded in the ADR below: a
  second tenant or a measured need for independent retrieval scaling.
- Retrieval is deterministic token overlap, not embeddings, because the
  corpus is small and controlled, the service must run offline, and the case
  study teaches grounding discipline, not vector search. The honest limit is
  recorded: no semantic matching.
- Pre-retrieval scope filtering (not post-retrieval): the enforcement point is
  the candidate filter before ranking. A post-filter would let restricted
  text reach the prompt-assembly step - one bug from a compliance incident.
- The tool gate implements the dual-key pattern: the model proposes, the
  caller's authority disposes.

## Decision record (ADR-002: pre-retrieval filtering)

Context: compliance requires restricted policies be invisible to agents, and
legal requires agents still learn that a restricted policy exists (routing).
Decision: filter candidates by the caller's resolved scope before ranking;
decline with a routing hint that names no restricted content. Rejected:
post-retrieval output filtering - a single filter bug leaks restricted text
into generation, and the audit would show retrievals compliance counts as
violations. Consequence: agents see slightly more declines; the decline text
is designed to make the right next step obvious.

## Failure modes

- No evidence in scope: decline with escalation path (audited).
- Tangential token overlap: the coverage rule declines instead of answering
  from a generic overlap (the "per kilogram" trap is a test case).
- Corrupted audit chain: verify() fails loudly; the runbook's first response
  step is to freeze and export the trail.
- Unknown caller: anonymous means no scope; no scope means no documents.

## Cost shape (scenario)

Deterministic retrieval costs microseconds; the design has no model calls, so
per-question cost is process time. In a real deployment the cost line item is
model inference through a [model gateway](../../system-design/09-model-gateway.md)
with a per-team budget; this case study keeps that as a documented future
extension, not a hidden assumption.
