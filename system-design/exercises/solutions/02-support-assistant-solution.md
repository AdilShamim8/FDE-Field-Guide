# Solution 2: the support assistant with permissions

A worked reference solution to [exercise 2](../02-support-assistant-permissions.md).

## 1. Retrieval architecture with permission enforcement

```
 Requester --(identity + role claims, verified)--> Assistant API
                                                       |
                                             Scope resolver
                                             (role -> allowed doc classes)
                                                       |
                                     Retrieval service ------------------+
                                                       |                  |
                                             Index (chunks + scope tag)   Audit log
                                                       |               (write path)
                                             Rank + assemble
                                                       |
                                         Grounding check (no evidence -> decline)
```

The enforcement point is the retrieval service's candidate filter: every query
carries the requester's resolved scope, and the index carries a scope tag per chunk
assigned at ingestion from the document manifest's ownership metadata. Filtering
happens before ranking, so an out-of-scope document cannot influence the answer or
appear in a citation. The shared read account is confined to the ingestion exporter,
which reads only the manifest and document content to build the index - never in the
request path.

## 2. Audit-record design

Each retrieval writes one append-only record: timestamp, requester id, role claims
used, query, document ids retrieved, verdict (answered, declined, review), and a
hash of the previous record. Storage is an append-only table with database-level
insert-only permissions for the service account. Tamper-evidence is the hash chain:
altering an old record breaks the chain at that point, and a nightly job verifies
the chain and alerts on any break. Records are never updated; corrections are new
records referencing the old one.

## 3. Decision record: filter placement

Decision: pre-retrieval scope filtering in the retrieval service. Context:
compliance requires that out-of-scope documents are not retrievable by agents, not
merely not shown; the store cannot enforce per-document ACLs this year. Rejected
alternative: post-retrieval filtering (retrieve everything, then remove
out-of-scope content from the prompt). Rejected because: the prompt assembly step
becomes a single point of total failure - one filter bug and a confidential playbook
section is in a model context - and because the audit trail would show retrievals
compliance considers violations even when the output was clean. The failure
post-retrieval filtering risks is silent scope leakage; the failure pre-retrieval
filtering risks is over-blocking (an agent gets a decline on something they could
see), which is safe, visible, and correctable.

## 4. Evaluation plan

Golden set composition: 40 questions from the handbook, 40 from the claims guide, 20
from the playbook, plus 20 written to be unanswerable in scope for the asking role
(grounding declines) and 10 cross-scope probes where the answer exists in the store
but outside the requester's class (permission declinations). Two automated checks
per change: (a) grounding and citation checks - the required documents appear in the
retrieval set and unanswerable probes decline with the review path; (b) permission
checks - cross-scope probes return zero out-of-scope document ids, asserted by the
test suite, not by inspection. The weekly-changed sources mean the golden set gets a
refresh pass on a published cadence with dates recorded.

## What this solution does not claim

It does not claim the document store is now compliant, or that the hash chain
proves anything about the store's own history - only about the new component's
audit trail. Document classification accuracy depends on the manifest's ownership
metadata being correct; that dependency is stated in the runbook.
