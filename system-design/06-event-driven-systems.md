# Event-driven systems for enterprise delivery

Reviewed 2026-12-26. Event-driven design is how enterprise systems stay loosely coupled:
the producer announces, the consumer decides. It is also how FDE projects acquire
duplication bugs, lost messages, and untraceable flows. This chapter teaches the
delivery-semantics rules that make events safe, with a locally runnable demonstration.

## What an event is

An event is a dated, immutable fact: ticket.created, invoice.voided,
exception.classified. It is not a command (which demands action) and not a query
(which requests data). Naming events as past-tense facts keeps producers ignorant of
consumers, which is the whole point: the customer's ticketing system can emit
ticket.created without knowing your assistant exists.

## Delivery semantics

- At-least-once is the only semantic an enterprise network actually delivers;
   exactly-once is built on top of it, never assumed. Every consumer is idempotent:
   see the idempotency-key discipline in [integrations](../engineering/02-apis-and-integrations.md).
- Ordering is per-key, not global. If two events for the same entity must be ordered,
   the design puts the ordering in the consumer's handling (compare sequence numbers
   or timestamps), not in hope about broker behavior.
- Poison events go to a dead-letter queue with their context intact; a consumer crash
   loop is worse than a deferred message.

## The outbox pattern

The classic failure: the database commit succeeds and the publish call fails, leaving
the rest of the enterprise without the fact. The outbox pattern writes the event to a
table in the same database transaction as the business change; a relay reads the
outbox and publishes, marking rows done. The cost is a relay process and a table to
monitor; the benefit is never having to explain missing events. A runnable
demonstration with tests lives at
`engineering/integrations/outbox_relay.py`.

## When not to use events

Events add moving parts: a broker, a relay, dead-letter handling, and replay
tooling. If the consumer is one internal module calling another inside the same
process, a function call is the honest architecture. Events pay when: more than one
consumer exists, consumers have different availability needs, or the producer must
not wait for the consumer. The [modular monolith chapter](07-modular-monolith-vs-microservices.md) keeps this decision honest.

## Traps

- Event-carried state transfer done blindly: consumers caching producer state must
   record the sync point or they drift permanently.
- Commands disguised as events: notify-user.requested is a command pretending to be
   a fact; the coupling returns through the naming.
- No replay story: an enterprise system that cannot replay its event history cannot
   recover a consumer that was down for a day.

## Related documents

- [Modular monolith and microservices](07-modular-monolith-vs-microservices.md) - the deployment shape events flow through
- [Data pipelines](../engineering/03-data-pipelines.md) - the batch/ingestion counterpart
- [Trade-offs and decision records](03-trade-offs-and-decision-records.md) - recording the event choice per flow

## Further reading

- [AWS Builders' Library](https://aws.amazon.com/builders-library/) - reliability guidance behind the delivery semantics (page bot-blocks automated fetch; verified via search 2026-12-26)
- [Fundamentals of Data Engineering](https://www.oreilly.com/library/view/fundamentals-of-data/9781098108298/) - O'Reilly; where event streams sit in the pipeline landscape
