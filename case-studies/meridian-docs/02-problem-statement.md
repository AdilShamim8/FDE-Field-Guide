# Problem statement - Meridian assistant engagement

Reviewed 2026-12-26. Filled from the [problem statement template](../../customer/templates/problem-statement-template.md).

## Statement

- Customer and unit: Meridian Logistics Group (synthetic), contact center.
- The people affected: 40 contact-center agents and 6 supervisors.
- The problem, in one sentence: policy answers depend on individual memory,
  take minutes to find, and are sometimes given for policies the answering agent
  is not permitted to see.
- Observed on: the discovery sessions and ticket data above, 2026-12-26.
- Confirmed by: the ops director (sponsor) and the contact-center supervisor.

## Symptoms and evidence

- 14 policy questions per agent per day at 6.2 minutes mean handle time
  (ticket-system timestamps, scenario input).
- 14 percent of policy questions escalate to a supervisor (ticket tags).
- About 3 restricted-topic questions per day reach agents first (compliance log).
- No citation practice: zero answers recorded as citing a policy section.

## Boundaries

- In scope: the policy-question workflow, the eight policy documents, the
  agent and supervisor roles, the compliance log requirement.
- Out of scope: shipment tracking questions, billing disputes, the customer
  records system UI, any change to the policy documents themselves.
- Verified constraints: data must not leave the tenant storage boundary; no new
  infrastructure budget this year; restricted policies stay restricted.
- Suspected, unverified: whether agents will accept a citation-first answer
  format (UAT will test this).

## Hypothesis

- The mechanism: answers are memory-based because retrieval is slower than
  memory and nothing enforces citation, so speed wins over correctness and
  permission boundaries lose.
- Cheapest test: put the policy documents in a searchable folder with a
  citation format rule for one week and measure handle time and escalation
  rate before any build.
- Disproof: if handle time and escalation do not move, the bottleneck is not
  retrieval, and an assistant is the wrong project.

## Evidence note

This statement is the synthetic scenario's problem definition. It contains no
ROI projection; the business impact document defines
what a real engagement would measure and when.
