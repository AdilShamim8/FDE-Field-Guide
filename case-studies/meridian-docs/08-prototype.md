# Prototype notes - Meridian assistant

Reviewed 2026-12-26. Synthetic scenario. The prototype-to-production arc is the
teaching point: the walking skeleton came first, the features after.

## Week 1: walking skeleton

- Goal: one question in, one cited answer out, one decline path, no scope.
  Result: knowledge_index.py plus a 30-line loop. Demonstrated to the
  supervisor with three questions: rate multiplier (answered, cited), driver
  hours (answered, cited), "zebra quantum tango" (declined, escalated).
- Supervisor verdict: "that is the answer format I want; now make it know who
  is asking."

## Week 2: the permission boundary

- Goal: agents and supervisors see different document sets. Result:
  scope_resolver.py; the restricted-claims question flips from answered to
  declined for the agent role. This is the commit where the case study earned
  its compliance story.
- Failure found while demonstrating: an agent asking a restricted-topic
  question still got a generic answer from token overlap ("per kilogram").
  That failure became the coverage rule (R5) and a permanent eval case.

## Week 3: audit and tool gate

- Goal: every decision logged, high-effect tools gated. Result: audit_log.py
  with hash chaining; propose_tool with the dual-key verdicts. The
  tamper-detection demo (edit a record, watch verify fail) became the
  compliance officer's favorite artifact.

## What the prototype deliberately did not do

- No persistence, no API server, no model calls, no UI. Each was a conscious
  deferral recorded here, not an omission discovered later. The lesson: the
  prototype exists to retire the riskiest assumptions (will the format be
  accepted, will the boundary work, will the audit satisfy compliance), not
  to be the product.
