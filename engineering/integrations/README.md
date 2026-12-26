# Enterprise integrations (runnable teaching code)

Reviewed 2026-12-26. Tested implementations of the integration patterns taught in
[APIs and integrations](../02-apis-and-integrations.md) and
[data pipelines](../03-data-pipelines.md). Each module is offline-testable:
transports, clocks, and stores are injected, so the tests run without any
network or paid service. None of this code has been run against a real
commercial system; every connector here talks to in-repo fakes, and the
repository says so wherever a connector is described.

- [oauth_token_manager.py](oauth_token_manager.py) - client-credentials token lifecycle with refresh-ahead caching
- [pagination.py](pagination.py) - offset versus cursor (keyset) pagination with loop guards
- [idempotent_sync.py](idempotent_sync.py) - watermark incremental sync with dedupe, retries, and dead letters
- [outbox_relay.py](outbox_relay.py) - the transactional outbox pattern with a retrying relay
- [circuit_breaker.py](circuit_breaker.py) - fail-count breaker with half-open recovery probes
- [crm_connector.py](crm_connector.py) - the patterns composed into a CRM-style connector: mapping, quarantine, throttling, breaker
- [mcp_style_tool_gateway.py](mcp_style_tool_gateway.py) - tool-execution gate with dual-key authorization, human approval, budgets, and a tamper-evident audit chain

## Tests

`python3 -m pytest tests/ -q` from this directory runs every module's suite.

## Boundaries

These are teaching implementations with deliberately honest limits: the fake
authorization server has no revocation semantics; the fake CRM is one dict;
the gateway's caller registry is not authenticated identity (see
[AUDIT.md](../../AUDIT.md) for the production boundary). The patterns are
production-shaped; the services they talk to are fake and labeled as such.
