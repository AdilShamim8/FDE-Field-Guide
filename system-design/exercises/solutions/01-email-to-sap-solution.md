# Solution 1: the email-to-SAP bridge

A worked reference solution to [exercise 1](../01-email-to-sap-bridge.md). Assumptions
are stated where the scenario leaves gaps; a real engagement verifies them.

## 1. Boundary diagram

```
 Mail system --(webhook: new mail)--> Intake service
                                         |
                                         v
                                   Validation + dedupe
                                   (idempotency key = message id)
                                         |
                              +----------+-----------+
                              |                      |
                          Parseable              Unparseable
                              |                      |
                        Transform to SAP          Quarantine + notify
                              |                   clerk (daily digest)
                              v
                     Outbox table (same transaction)
                              |
                     Relay (bounded, retried, dead-letter)
                              |
                              v
                     SAP RFC writer (pool-aware)
                              |
                     Write-ack rows -> reconciliation report
```

Failure paths: webhook loss detected by a periodic inbox sweep comparing message ids
against processed rows; relay failure leaves rows in the outbox (visible, countable,
retried); SAP rejection marks the row failed with the RFC error code and routes to the
same human queue as unparseable input.

## 2. Requirements (excerpt with the numbering discipline)

- R1. The system shall accept a new-mail webhook, extract the message id, and record
  the email as received within 5 seconds, under normal load.
  Verification: integration test with a synthetic webhook payload.
- R2. The system shall return the stored result for a webhook delivered twice with
  the same message id without creating a second SAP write.
  Verification: duplicate-webhook test asserting one outbox row.
- R3. The system shall parse supplier CSVs per the registered schema map and reject
  rows failing validation to the quarantine queue with the offending field and
  reason, within the same hour.
  Verification: fixture with the concatenating supplier's row.
- R4. The system shall complete all outbox writes for a day's mail before 02:00
  local time given at most 300 emails and the shared 3-second SAP budget.
  Verification: replay of a 300-email synthetic day against the stub SAP with the
  pool limit enforced, asserting completion time.
- R5. The system shall expose a reconciliation count (received, parsed, quarantined,
  written, failed) queryable by the clerk without a database console.
  Verification: UI/API test of the counts endpoint.

## 3. Decision record: parse-and-transform

Decision: a per-supplier schema map with strict validation, human quarantine for
everything that fails, and an outbox-table relay into SAP. Context: 60 suppliers
with drifting exports and a no-changes answer from all of them; the failure that
matters is a quiet mis-post to SAP, not a slow clerk. Rejected alternative: a
model-based extractor that reads any attachment directly. Rejected because: the
scenario gives no labeled examples to evaluate against (no ground truth), and an
extraction error inside SAP is expensive to unwind; the deterministic map with
quarantine has a bounded, testable error class. Revisit trigger: if quarantine
exceeds 10% of daily volume for two consecutive weeks, the schema map approach is
losing and the model-based extractor with a labeled evaluation set becomes the
candidate - with its evaluation cost computed first.

## 4. Failure-and-recovery matrix (excerpt)

- Webhook path is down: detected by inbox sweep diff; recovery is the sweep's
  catch-up enqueue; no email is lost because the mail system is the durable source.
- SAP pool exhausted by the other integrations: detected by relay queue depth and
  RFC timeout counters; recovery is backoff plus the plant's existing pool owner;
  in-flight rows stay in the outbox, visible in the reconciliation count.
- The concatenating supplier changes format again: detected by quarantine volume
  per supplier; recovery is a schema-map version bump, never a code deploy for a
  formatting change.

## What this solution does not claim

No extraction accuracy is claimed (quarantined rows go to a human). No SAP latency
is claimed beyond the budget arithmetic. The numbers are scenario inputs, not
measurements of a real plant.
