# Solution 3: the batch window that shrank

A worked reference solution to [exercise 3](../03-batch-window-shrunk.md).

## 1. Three options

- Optimize the batch: skip rows whose source change-timestamp and content hash match
  the last enrichment. 3% daily change on 40 GB means the effective nightly work
  drops to roughly 1.2 GB plus the comparison pass; six hours becomes tens of
  minutes at the scenario's stated per-row cost. Cost: a change-detection mechanism
  (watermark + hash per row) and its correctness tests. Risk: a silently wrong
  watermark drops real changes - mitigated by a daily count reconciliation between
  ledger changes and enriched rows.
- Event-driven incremental: process each change as the ledger emits it. Cost: the
  ledger's quarter of work, a broker, consumers, dead-letter handling, replay
  tooling, and on-call for a new always-on component the bank does not currently
  operate. Risk: the regulatory export now depends on event delivery being complete
  by 05:45, which needs an explicit completeness proof.
- Both, staged: shrink the batch now (weeks, low risk, no ledger dependency), and
  build the event path against measured intraday value with the analytics team as
  its sponsor. Cost: doing both, but the second is a decision made with evidence.

## 2. Delivery semantics for the event option

At-least-once from the ledger means every consumer dedupes: the enrichment write is
keyed on (statement id, change sequence), so a redelivered event updates the same
row rather than appending. Ordering is per statement id (the ledger's sequence
number), enforced at write time by comparing against the stored sequence; a late
lower sequence is logged and skipped. The regulatory export's completeness proof:
at 05:30, export generation reconciles the count of ledger change events received
(plus the last-seen sequence watermark) against the enriched rows and fails loudly,
halting the export, on any gap; the export manifest records counts and a content
checksum. The export is provably complete because it refuses to run otherwise -
the proof is a gate, not a report after the fact.

## 3. Migration plan

- Stage 1: add watermark/hash change detection to the existing batch; run in
  shadow (both paths process everything, compare outputs) for two weeks; measure
  the runtime and the divergence count. Rollback: flip the flag off; the old
  full-process path is untouched.
- Stage 2: cut the optimized batch over as the producer of the morning report. The
  parallel comparison keeps running one final week. Rollback: republish from the
  old path (kept deployable for the quarter).
- Stage 3 (only with the analytics sponsor's commitment and the ledger's event
  work delivered): the event path enriches intraday into a separate store; the
  morning report keeps using the batch until event-path completeness has passed
  its 05:30 gate for 30 consecutive days. Rollback: the report's source flag flips
  back; nothing downstream notices.

## 4. Decision record

Decision: stage now - optimize the batch in weeks, defer the event architecture to a
measured decision. Context: the batch is not the constraint once 97% of rows are
skipped; the event path's real benefit is intraday freshness, whose value is
unproven and whose first beneficiary is a team that has not been promised it.
Revisit trigger: the ledger's event capability ships, and a named consumer with a
budget asks for intraday data in writing. Rejected: full event-driven cutover now,
because it converts a working nightly report into an always-on dependency for a
bank that does not yet operate one, before the value is measured.

## What this solution does not claim

The runtime estimates are arithmetic from scenario inputs (rows, per-row cost),
not benchmarks of the bank's estate. The 3% change rate is a scenario constraint, a
number a real engagement would measure before trusting.
