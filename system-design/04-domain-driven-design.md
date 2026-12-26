# Domain-driven design for enterprise FDEs

Reviewed 2026-12-26. FDEs inherit customer domains under deadline, and the cost of getting
them wrong appears as integration bugs nobody can localize. This chapter teaches the
parts of DDD that pay off inside a deployment: the shared language, the bounded
context, and the translation between contexts. It uses original examples; it does not
reproduce book text.

## Why DDD matters inside a customer's estate

An enterprise customer already has a domain model - several, in fact. Sales has an
"account", billing has an "account", and support has a "contact" that is sometimes an
account. None of them is wrong; each serves a different job. The FDE failure mode is
building one integration model that quietly mixes them: syncing the CRM account id
into the billing account field and producing invoices for the wrong legal entity.

Domain-driven design names this problem and gives it a boundary discipline. A bounded
context is a boundary inside which one term has one meaning. Translation between
contexts is explicit design work, done once, at a named seam, rather than implicitly
by whatever field names happen to line up.

## The three DDD pieces an FDE actually uses

1. Ubiquitous language. Use the customer's words in code, documents, and
   conversations. If the customer says "dispatch exception", the module is named
   dispatch_exceptions, not "inbound_event_type_7". When two teams use one word for
   different things, the vocabulary split is a design finding, not a wording
   preference to smooth over.
2. Bounded contexts. Draw the customer's systems as contexts with explicit
   boundaries: CRM, billing, support, and the new assistant you are building are four
   contexts. Each keeps its own model. The integration work is the translation maps
   between them, written down and owned.
3. Aggregates and consistency. An aggregate is a cluster of data that changes together
   under one rule set. Aggregates tell you transaction boundaries: what must be
   written atomically, and what may lag behind and be reconciled. In the enterprise
   setting, aggregate boundaries are usually the customer's existing transaction
   boundaries, and your job is to respect them, not invent new ones.

## The context-mapping work product

For any integration, produce a one-page context map before writing the connector:

- Each system as a box with its own nouns and their definitions.
- The relationships: partnership, customer-supplier, conformist, or anticorruption.
- For each data flow between boxes, the translation rule and who owns it.
- The shared-kernel warning: any field two contexts both write is a defect in
   waiting; name it and assign one owner.

The anticorruption layer is the FDE's best friend: a translation module on your side
of the boundary that converts the customer's legacy structures into your model, so
their changes surface as compile-time maintenance instead of runtime surprises.

## Worked example: the account-id collision

A support assistant looks up customer records by the email the requester types.
Discovery shows email is not unique in the CRM (shared mailboxes), the billing system
keys on a contract number, and support's own tool keys on a case id. The design: the
assistant is its own bounded context with a requester model; an anticorruption layer
maps each source's identifiers into a canonical requester profile; the profile stores
the source, the source id, and the confidence of the match. Nothing downstream sees a
raw CRM account id. When the customer's CRM admin renames a field, the breakage lands
in one translation module with one test file.

## Traps

- Modeling the customer's org chart instead of their domain. Departments reorganize;
   the work does not.
- One model to rule the estate. The moment your canonical "customer" entity must
   serve sales, billing, and support, it serves none of them well and every change is
   a negotiation.
- Skipping the language audit. Run one meeting where each team's definitions of the
   top ten nouns are written side by side; the disagreements found are the integration
   backlog.

## Related documents

- [Trade-offs and decision records](03-trade-offs-and-decision-records.md) - recording these boundary decisions
- [Architecture for customer systems](01-architecture-for-customer-systems.md) - the constraint matrix any context map must respect
- [ADR template](../customer/templates/architecture-decision-record-template.md) - where each boundary decision is recorded
- [APIs and integrations](../engineering/02-apis-and-integrations.md) - the client-side discipline across these boundaries

## Further reading

- [Learning Domain-Driven Design](https://www.oreilly.com/library/view/learning-domain-driven-design/9781098100124/) - Vlad Khononov, O'Reilly; the bounded-context discipline this chapter compresses
- [Fundamentals of Enterprise Architecture](https://www.oreilly.com/library/view/fundamentals-of-enterprise/9781098159368/) - O'Reilly; where DDD sits in a broader EA practice
