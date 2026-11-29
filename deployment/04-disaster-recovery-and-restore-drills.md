# Disaster Recovery and Restore Drills

Evidence status, reviewed 2026-11-29: the recovery objectives, backup design, and drill runbooks below are our recommendations. No customer deployment in this repository exercises them; the local reference restarts with empty state and is the standing example of what "no recovery story" looks like. Treat this chapter as the plan an engagement needs, not a record of one executed.

This file is for FDEs preparing a go-live or stabilizing a deployed system. You get the recovery-objective conversation to have before launch, a backup design that separates what is replaceable from what is not, a restore-drill runbook that produces evidence rather than confidence, and the hypercare protocol for the first weeks after cutover. The [production readiness checklist](03-production-readiness-checklist.md) gates launch on operational items; this chapter is the depth behind those rows.

## Recovery objectives before launch

Define two numbers with the customer before go-live, because every backup and drill decision follows from them:

- RPO (recovery point objective) - how much data loss is acceptable, stated in time. A queue-based ingestion pipeline with replays can often accept minutes; a writeback system of record cannot accept any.
- RTO (recovery time objective) - how long the business tolerates the system being down or degraded. This number decides whether the recovery path is a redeploy from images, a warm standby, or a documented manual procedure.

Write both numbers into the runbook with the date they were agreed and the name of who agreed them. Objectives set in an incident are not objectives; they are regrets. Where the numbers are unknown, the honest default is to design for the worst plausible case and say so in the readiness review, rather than to assume the customer will accept whatever the design happens to deliver.

## Backup design

Separate the estate into what is replaceable, what is recoverable, and what is neither:

- Replaceable - compute, containers, and configuration under version control. Back these up as images and pinned versions; their recovery is a redeploy, and the drill verifies the redeploy works from a clean environment.
- Recoverable - the data of record: queues, databases, evaluation sets, and the decision records that explain them. Back these up on a schedule derived from the RPO, with retention long enough to cover a defect discovered weeks later, and store them somewhere a regional failure cannot reach.
- Neither - external systems the customer owns. Document their recovery owners instead of pretending to back them up; your runbook names the contact, not the mechanism.

Two design rules that earn their keep: backups must be immutable or write-once where the threat model includes accidental or malicious deletion, and every backup must carry enough metadata (versions, schema, provenance) that a restore produces a working system rather than a pile of files. An encrypted snapshot without a recorded key id is not a backup; it is a hostage situation.

## Related documents

- [Production readiness checklist](03-production-readiness-checklist.md) - the launch gate this chapter deepens
- [Prototype to production](01-prototype-to-production.md) - promotion stages and rollback tripwires
- [Debugging methodology](../troubleshooting/01-debugging-methodology.md) - incident response the drills rehearse
- [Handover triad](../customer/01-engagement-lifecycle.md) - who owns recovery after the FDE leaves

## Further reading

- [Google SRE: emergency response](https://sre.google/sre-book/emergency-response/) - the response discipline drills rehearse
- [Google SRE workbook: postmortems](https://sre.google/workbook/postmortem-culture/) - what each drill's findings feed
