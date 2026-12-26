# Runbook - Meridian assistant

Reviewed 2026-12-26. Written to the bar in the handover template: another person
runs the system from this page alone.

## Start

From `portfolio/case-study-meridian`:

```bash
python3 -m pytest meridian/tests/ -q      # pre-start check: all green
python3 -m meridian.evals                  # pre-start check: 10/10
python3 -m meridian.demo                   # optional: scripted session
```

There is no server to start in the teaching deployment; the assistant is a
library invoked by the demo or by tests. The real deployment runs it behind the
customer's gateway (see the deployment plan).

## Health check

- Tests green and evals 10/10 means the corpus, index, boundary, and audit are
  all functioning. This is the health check.

## Common failures and responses

- An eval case fails after a corpus edit: the edit changed grounding or scope;
  do not merge. Restore the corpus or add the case as the new expected
  behavior, with the reason in the case id.
- Chain verification fails: stop, export the trail, page the compliance
  owner. Do not "fix" records in place; corrections are appended.
- Declines spike: check the corpus sync first (missing documents), then the
  role registry (callers resolving anonymous).
- Everything declines: the corpus is empty or the scope resolver has no
  roles; the metrics() action counts point at which.

## Escalation

- Boundary questions (which role sees what): supervisor, then legal
  operations; the decision is recorded as an ADR, not a chat reply.
- Chain or audit questions: the compliance officer; see the security review
  for the residual-risk list.
