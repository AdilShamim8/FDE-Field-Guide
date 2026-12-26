# Business impact measurement - Meridian assistant engagement

Reviewed 2026-12-26. Synthetic scenario. This document defines what a real
engagement would measure; it reports no achieved numbers, and that restraint
is the teaching point.

## Measurement design

- Baselines: from the [success metrics](05-success-metrics.md), recorded
  before delivery from named ticket queries on a named date.
- Post-delivery: the same queries, the same window length, the same
  extraction method; movement reported as before/after with the dates.
- Attribution: report handle time WITH escalation rate and citation rate
  together; the three numbers triangulate. Handle time alone rewards
  guessing.

## The ROI shape (computed honestly, no invented savings)

Costs (a real engagement measures these exactly):

- Implementation: engineering weeks times loaded rate (scenario: 4 weeks).
- Run: process cost (trivial here) plus, if model-backed later, inference
  spend through a budgeted gateway.
- Maintenance: corpus review cadence plus eval upkeep (est. hours per month,
  labeled an estimate).

Benefits (only what the ticket data can show):

- Handle-time minutes saved per question times questions per day times
  agent loaded rate - each factor from the ticket system, not asserted.
- Escalation minutes returned to supervisors.
- Compliance incidents avoided (restricted-topic questions answered by
  agents): count times the documented per-incident cost.

An ROI calculator (added in this mission under customer/roi) makes precisely
this arithmetic visible and assumption-auditable: every input is a named
parameter with a source column, and the output is a payback range, not a
point estimate.

## What this case study claims

Nothing measured. The scenario's numbers are inputs to show the method. A
real engagement publishes the before/after only after the post-delivery
window closes, and the [handover](19-handover.md) makes the measurement owner
explicit so the report actually happens.
