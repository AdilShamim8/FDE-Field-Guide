# Modular monolith and microservices for FDE delivery

Reviewed 2026-12-26. The single most consequential architecture decision inside a
customer environment is deployment shape, and it is usually made by fashion rather
than constraint analysis. This chapter gives the decision framework and the honest
default for FDE work.

## The honest default

Inside one customer's environment, the default is a modular monolith: one
deployable application whose internals are strictly separated into modules with
explicit interfaces and one-directional dependencies. It is the default because the
customer's constraints that argue for it are almost always present:

- One team (often two to five engineers including you) will operate the system.
- The customer's deployment pipeline can run one service; each additional service
   multiplies the operational surface they inherit at handover.
- The customer's observability estate monitors processes and hosts, not service
   meshes.
- The domain, whatever the customer says, has not yet proven the boundaries that
   microservices would freeze in place.

Microservices are not wrong; they are expensive. They pay when boundaries are known
and stable, when independent scaling is measured as necessary, and when separate
teams own separate lifecycles. An FDE engagement rarely starts with any of the three
verified, and a system that starts as a monolith with clean module seams can extract
a service at the seam when one of the three becomes true - in one reviewed
migration, not a rewrite.

## Module rules inside the monolith

A modular monolith earns its name through enforced seams, not aspiration:

1. Each module has an explicit interface package; nothing outside it imports module
   internals. This rule is lintable and tested.
2. Dependencies point one way: outer capabilities may depend on the core domain,
   never the reverse. The dependency graph is acyclic and checked.
3. Each module owns its data. No module reads another module's tables; cross-module
   reads go through the interface, which is where translation and authorization
   live. This is [domain-driven design](04-domain-driven-design.md) applied to
   deployment.
4. One process, one database schema namespace per module, and one migration chain.
   The operational simplicity is the point.

## The extraction decision

Record the trigger that would extract a module into a service, and review it
quarterly with the customer. Legitimate triggers: a module with a different
availability requirement (measured, not felt), a module with a different data-sovereignty
requirement, or a module handed to a different team. Everything else - "it would be
cleaner", "the cool kids do it" - is recorded as a rejected alternative in the ADR.

## Worked comparison

| Concern | Modular monolith | Microservices from day one |
|---|---|---|
| Deploy frequency | One pipeline, coordinated | Per-service, independent |
| Local debugging | One process, one stack trace | Cross-service tracing from day one |
| Failure isolation | Process-level, blast radius controlled by module discipline | Network-partition-level |
| Handover surface | One runbook, one dashboard | N runbooks, a mesh, a broker |
| Extraction cost later | Review at a seam | Already paid, boundaries may still be wrong |
| First-year cost | Lowest | Highest |

The table is a decision aid, not a verdict; the ADR records the customer-specific
reasoning either way.

## Related documents

- [Domain-driven design](04-domain-driven-design.md) - the boundary discipline modules inherit
- [Trade-offs and decision records](03-trade-offs-and-decision-records.md) - record this decision with its trigger
- [Deployment](../deployment/README.md) - what the chosen shape must deploy like

## Further reading

- [Fundamentals of Enterprise Architecture](https://www.oreilly.com/library/view/fundamentals-of-enterprise/9781098159368/) - O'Reilly; deployment-shape trade analysis
- [AWS Architecture Center](https://aws.amazon.com/architecture/) - reference patterns for both shapes
