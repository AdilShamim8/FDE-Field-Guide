# Security review - Meridian assistant

Reviewed 2026-12-26. Synthetic scenario. The review follows the threat classes in
[security and compliance](../../engineering/05-security-and-compliance.md);
each row names the implemented mitigation.

## Threat classes and mitigations

| Threat | Class | Mitigation (implemented and tested) |
|---|---|---|
| Restricted policy leaks to an agent | Excessive data exposure | Pre-retrieval scope filtering; evals assert zero forbidden citations |
| Prompt injection via policy text | Prompt injection | Documents carry no authority; tool gate checks caller role, not proposal confidence |
| Tampered compliance record | Tampering | Hash-chained audit; verify() detects edits and deletions |
| Sensitive ids in logs | Sensitive disclosure | Write-time redaction of configured keys |
| Runaway tool effects | Excessive agency | High-effect tools gated on scope + approval; budget rules in the teaching gateway |
| Anonymous access | Broken access control | No role, no scope, no documents; the eval's anonymous probes |

## Compliance boundary (stated honestly)

The role registry is simulated, not authenticated identity; this is the same
production boundary the reference project carries in AUDIT.md. What the case
study establishes is the CONTROL SHAPE: where the filter sits, what the audit
records, how tampering is detected. A production deployment replaces the
simulated registry with the tenant's identity provider and re-runs the same
tests.

## Residual risks (recorded)

- Retrieval-side: token overlap cannot detect paraphrased restricted
  content if the corpus itself mislabels a document's scope. Corpus
  governance (owner + scope review per document) is the compensating control.
- Caller-side: a supervisor account used by an agent bypasses the boundary;
  identity (unique accounts, SSO) is the real-world control, out of scope here.
