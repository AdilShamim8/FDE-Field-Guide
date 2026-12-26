# Exercise 3: the batch window that shrank

A synthetic scenario. Produce the outputs, then compare with the
[worked solution](solutions/03-batch-window-solution.md).

## Scenario

A regional bank (synthetic) runs a nightly batch that pulls every account statement
change from the core ledger, enriches it, and publishes a consolidated morning
report at 06:00. The batch starts at 23:00 and takes six hours; the ledger team has
just announced that the window is moving to 01:00-04:00 for infrastructure
maintenance on the old schedule.

The FDE is asked to make the enrichment fit the new window. Discovery finds:

- The batch reads the full day's changes (about 40 GB) and processes every row
  every night, although only about 3% of rows change after their first enrichment.
- Enrichment is idempotent per row (same row in, same result out) but not free:
  each row costs about 90 ms of CPU.
- Downstream consumers of the morning report: two dashboards that read at 06:10, a
  regulatory export that must be complete by 05:45, and an analytics team that
  would also like intraday data but has never been promised it.
- The ledger can, with one quarter of work on their side, emit a change event per
  committed statement within a minute of commit.

## Required outputs

1. A comparison of three options: optimize the batch, move to event-driven
  incremental processing, or both staged. Name what each costs and risks.
2. The delivery-semantics design for the event-driven option: at-least-once
  handling, ordering, and how the regulatory export stays provably complete.
3. The migration plan: what runs in parallel, what is measured before cutover, and
  the rollback at each stage.
4. A decision record choosing one path with its revisit trigger.

## Grading notes

The strong solution refuses to present event-driven as free: it counts the moving
parts (broker, relay, dead-letters, replay tooling) against a batch that already
works 94% of the time it did before. It protects the regulatory export with a
completeness proof (counts and checksums reconciled at 05:30), not with hope. The
best answer usually stages: shrink the batch by skipping unchanged rows first,
then decide about events with the quarter of measured data in hand.
