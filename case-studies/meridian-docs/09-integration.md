# Integration design - Meridian assistant

Reviewed 2026-12-26. Synthetic scenario. The integrations a real deployment needs,
mapped to the runnable [integrations module](../../engineering/integrations/README.md)
that teaches the same patterns.

## Integration inventory

- Ticket system (heatmap feed): read-only API; sync pattern: watermark
  incremental pull with the idempotent sync engine
  ([idempotent_sync.py](../../engineering/integrations/idempotent_sync.py));
  at-least-once redelivery is deduped by ticket id plus revision.
- Policy document store: the corpus sync; cursor pagination
  ([pagination.py](../../engineering/integrations/pagination.py)) over the
  document listing, because documents change while being listed.
- Agent directory (roles): the source of the role registry; in the teaching
  implementation the registry is simulated ([scope_resolver.py](../../portfolio/case-study-meridian/meridian/scope_resolver.py)) because real identity is the production
  boundary in AUDIT.md.
- Compliance log export: the audit trail ships nightly; the exporter walks
  the hash chain and refuses to export a broken one.

## Patterns applied and where they live

| Pattern | Where taught | Where used here |
|---|---|---|
| Watermark incremental sync | idempotent_sync.py | heatmap feed |
| Cursor pagination | pagination.py | document listing sync |
| Idempotency on writes | idempotent_sync.py | ticket dedupe |
| Retry with breaker | circuit_breaker.py | ticket API client |
| Token lifecycle | oauth_token_manager.py | ticket API auth |
| Outbox for export events | outbox_relay.py | compliance export |

## Boundaries

Every integration above is design-level for this case study: the corpus is
in-repo, the ticket system is synthetic, and the connectors are the teaching
module's, not production clients tested against real systems. A real
engagement's integration document names the exact API versions, rate limits,
and a sandbox test record for each row.
