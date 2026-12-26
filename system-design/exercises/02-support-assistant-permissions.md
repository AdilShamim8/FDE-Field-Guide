# Exercise 2: the support assistant with permissions

A synthetic scenario. Produce the outputs, then compare with the
[worked solution](solutions/02-support-assistant-solution.md).

## Scenario

An insurance group (synthetic) wants an assistant that answers policy questions from
three document sources: the public product handbook, the internal claims-handling
guide, and the fraud investigation playbook. All three live in one document store
today, with no per-document access control: the store has one shared read account.

People who will use it: 400 contact-center agents (handbook + claims guide), 60
claims handlers (all three), and a 12-person SIU fraud team (playbook only matters to
them; the playbook's own introduction says its contents are confidential).

Constraints, as verified in the scenario:

- The document store cannot be modified this year, but it can export a manifest with
  per-document ownership metadata.
- Compliance requires that no agent can retrieve a document outside their role's
  scope, and requires an audit trail of every retrieval with the requester, the
  document, and the time.
- The assistant must answer only from retrieved documents and must decline with a
  review path when retrieval returns nothing in scope.
- Two of the three document sets change weekly; one is frozen pending a legal review.

## Required outputs

1. A retrieval architecture that enforces permission at retrieval time, with the
  enforcement point named precisely.
2. The audit-record design: fields, storage, and what makes it tamper-evident.
3. A decision record on filtering placement: pre-retrieval scope filtering versus
  post-retrieval output filtering, with the failure each risks.
4. An evaluation plan: the golden set's composition and the two automated checks
  that run on every change.

## Grading notes

The strong solution notices that the shared read account is the actual security
boundary problem and solves enforcement in the new component rather than hoping to
fix the store. Post-retrieval filtering answers fail the compliance requirement
outright; the exercise is built to catch that.
