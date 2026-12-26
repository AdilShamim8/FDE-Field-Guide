# Deployment plan - Meridian assistant

Reviewed 2026-12-26. Synthetic scenario. The deployment story is deliberately
modest: one process, one command, CPU-only.

## Phases

- Phase 1 (the teaching deployment): the assistant runs as one Python process
  on the ops team's machine or the smallest instance the customer runs; the
  corpus is the in-repo JSON; the audit log is process-local and exported
  nightly. This is what the runbook operates.
- Phase 2 (designed, not built): behind the customer's gateway with
  identity-provider roles feeding the scope resolver; the audit trail to
  durable storage. The architecture document already separates the modules so
  this phase changes wiring, not design.
- Phase 3 (future work): model-backed generation through a model gateway with
  per-team budgets; the grounding and eval layers stay as the control plane.

## Promotion gates (from the deployment section's readiness discipline)

- All tests green; all golden eval cases pass (automated, in CI).
- The UAT script completed by two agents and one supervisor, with
  sign-offs recorded.
- The runbook rehearsed: a supervisor who has never seen the
  system starts, health-checks, answers a question, and stops it, unaided.

## Rollback

Phase 1 is one process: stop it, and the floor returns to memory-and-folder
answering. The decline-and-escalate design means the assistant failing open
cannot produce policy answers; it fails to silence, which is the safe
direction.
