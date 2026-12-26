# Monitoring design - Meridian assistant

Reviewed 2026-12-26. Synthetic scenario; follows the dual-plane pattern in
[monitoring and reliability](../../ai/04-monitoring-and-reliability.md).

## The metrics that matter here

- Answer/decline ratio by day (the assistant's honesty dial: a sudden
  answer-rate jump is a retrieval or scope regression, not a win).
- Decline reasons split: no-evidence versus no-scope. No-scope declines
  route supervisors to access requests; no-evidence declines route the
  content owner to corpus gaps.
- Audit chain verification result (nightly; any failure pages the owner -
  a broken chain is a compliance event, not a log glitch).
- Tool-gate verdict mix: needs-approval volume by tool; a spike signals an
  operational bottleneck upstream of the assistant.

## Instrumentation (implemented)

The assistant exposes metrics() - action counts from the audit trail. The
teaching point: the audit trail IS the telemetry; when every decision is
recorded with its reason, monitoring is an aggregate over the trail, and no
separate logging path drifts out of sync with what actually happened.

## Alerting (design)

- Nightly chain-verify failure: page the compliance owner.
- Decline rate above 40 percent for two consecutive days: notify the content
  owner with the top decline queries.
- Zero interactions in a business hour during rollout: check the process;
  silence is also an incident.
