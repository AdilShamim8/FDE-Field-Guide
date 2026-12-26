# Handover package - Meridian assistant

Reviewed 2026-12-26. Synthetic scenario; follows the
[handover template](../../customer/templates/handover-package-template.md).

## System

- The Meridian assistant, one Python process, the in-repo synthetic corpus.
- To: the contact-center supervisor (business owner) and the IT lead
  (technical owner), named in the stakeholder register.

## The package

- Runbook (meridian-docs/runbook.md): start, health check, common failures,
  escalation.
- [Architecture](07-architecture.md) with the ADR: the design decisions and
  their triggers, including the modular-monolith extraction trigger.
- [Evaluation plan](13-evaluation.md): how correctness is proven and how new
  golden cases are added.
- [Security review](14-security-review.md): the boundary, the residual risks,
  the simulated-registry caveat stated without softening.
- [Improvement backlog](20-improvement.md): what is knowingly not built.

## Acceptance (the rehearsal bar)

- The supervisor answered three policy questions using only the runbook and
  the README: recorded with names and dates in a real engagement.
- The IT lead rebuilt the corpus from the generator and reproduced the test
  suite: recorded.
- The compliance officer watched a chain-tamper demonstration fail
  verification: recorded.

## Open items at handover

- The approval console (backlog item 1), the identity-provider integration
  (production boundary), the model-backed generation phase - all listed with
  owners in the backlog, not hidden.
