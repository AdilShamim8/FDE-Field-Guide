# Requirements - Meridian assistant

Reviewed 2026-12-26. Numbered and testable; verification method per requirement.
The runnable implementation in `portfolio/case-study-meridian` satisfies these
requirements in their teaching form; the golden eval cases map one-to-one onto
them.

- R1. The assistant shall answer a policy question only from retrieved policy
  sections, and every answer shall cite the sections used.
  Verification: eval case gen-rates (citation required).
- R2. The assistant shall decline questions with no in-scope evidence and
  offer the escalation path.
  Verification: eval case unanswerable.
- R3. The assistant shall not return or cite a restricted-scope section to a
  caller whose role does not include the restricted scope.
  Verification: eval cases restricted-claims-agent, restricted-insurance-agent
  (decline with zero citations).
- R4. The assistant shall answer restricted-scope questions for callers whose
  role includes the restricted scope.
  Verification: eval cases restricted-claims-sup, restricted-insurance-sup.
- R5. A question whose distinctive terms match no in-scope section shall
  decline even if generic tokens overlap, rather than answer from a tangent.
  Verification: test_assistant coverage tests; eval case restricted-claims-agent
  (the "per kilogram" trap).
- R6. Every answer, decline, and tool decision shall be written to the audit
  trail with caller, action, and detail, and the trail shall detect tampering.
  Verification: test_audit_log chain and tamper tests.
- R7. Sensitive fields (customer id, shipment id, declared value) shall be
  redacted at audit write time.
  Verification: test_audit_log redaction tests.
- R8. High-effect tool calls (cancel shipment, rebook pickup) shall require
  recorded human approval and the restricted scope; read tools shall require
  only an assigned role.
  Verification: test_assistant tool-gate tests.

## Non-functional requirements

- Latency (scenario target): under one second per question locally; the
  deterministic service runs in milliseconds.
- Operability: one process, one command to start, a health check, a runbook.
- Explainability: every answer reconstructable from its citations.
- Data: synthetic corpus in-repo; no external data; no persistence beyond the
  process.

## Evidence note

Requirements here are the teaching shape of a real requirements document. The
verification column is what keeps a requirement honest: it names the exact test
or eval case that proves it.
