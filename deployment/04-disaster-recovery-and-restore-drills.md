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

## The restore drill

Run the drill quarterly, or after any change to the backup design, and produce three artifacts: a timed log, the runbook diffs the drill uncovered, and a pass or fail against the agreed RTO. The drill that finds nothing wrong with the runbook has not been run honestly.

1. Announce the drill, then execute it as if it were real: the operator who would be paged drives, following only the runbook, with the FDE observing and timing.
2. Simulate the failure the recovery path claims to handle - a lost volume, a corrupted database, a region-level outage of the replaceable tier.
3. Restore to a clean environment, not the broken one, and measure wall-clock time from start to verified recovery.
4. Verify integrity with a reconciliation check - record counts, checksums, a sample query the business recognizes - rather than trusting the restore tool's exit code.
5. Write the timed log, fix every runbook step that was wrong, ambiguous, or ordered badly, and rerun until one clean pass fits inside the RTO with margin.
6. Record the result in the readiness review. A drill that exceeds the RTO is a launch-relevant finding even when nothing broke.

The strongest version is operator-led from start to finish: recovery that only works when the vendor drives it is not recovery, it is dependence. This is the same drill-based proof the [interview practice](../interviews/17-practice-drill-bank.md) trains and the [handover gate](../customer/01-engagement-lifecycle.md) enforces.

## Hypercare and steady state

The first two weeks after cutover are their own operating mode. Plan them as explicitly as the deployment:

- Watch the five metrics that were chosen at design time, not every dashboard: error rate, latency at the service boundary, defect-ledger rate, queue depth, and one business metric the customer recognizes.
- Keep the kill-switch warm: the rollback path stays deployed and exercised weekly during hypercare, and every change goes through the same promotion gates as launch rather than direct hotfixes.
- Hold a fifteen-minute daily review with the operator for the first week, then twice weekly; end each one with the question "what would make you comfortable without us".
- Exit by criteria, not by calendar: the operator has executed one real drill unaided, the defect-ledger rate has been stable for five business days, and the open incident list is empty or owned. Write the exit note and hand the pager formally - the [handover triad](../customer/01-engagement-lifecycle.md) describes the full protocol.

## Backup verification automation

A backup that is not periodically verified is an assumption with storage costs. Automation turns the [restore drill](#the-restore-drill) from a quarterly event into a continuously measured property:

- Scheduled restore - a job that restores the latest backup into an isolated environment on a schedule, timestamps the result, and reports restore duration against the RTO. Duration trending upward is an early warning that the data volume has outgrown the recovery path.
- Integrity probes - post-restore checks that go deeper than success: record counts reconciled against the source at backup time, sampled row checksums, and one application-level query the business recognizes. A restore that completes with silent partial data is more dangerous than a restore that fails.
- Alert on absence, not just failure - a backup that stops being taken is the more common failure mode; the monitor alerts when no new verified backup exists within its schedule window, which is a clock check, not a job check.
- Report retention - every automated verification writes one line to a durable log: timestamp, backup id, duration, integrity result. The log is what the readiness review reads, and it is the artifact an auditor means by "evidence of recovery capability".

We recommend keeping the quarterly operator-led drill even with automation in place, because automation verifies the backup while the drill verifies the people - and the [handover gate](../customer/01-engagement-lifecycle.md) is a people property.

## Related documents

- [Production readiness checklist](03-production-readiness-checklist.md) - the launch gate this chapter deepens
- [Prototype to production](01-prototype-to-production.md) - promotion stages and rollback tripwires
- [Debugging methodology](../troubleshooting/01-debugging-methodology.md) - incident response the drills rehearse
- [Handover triad](../customer/01-engagement-lifecycle.md) - who owns recovery after the FDE leaves

## Further reading

- [Google SRE: emergency response](https://sre.google/sre-book/emergency-response/) - the response discipline drills rehearse
- [Google SRE workbook: postmortems](https://sre.google/workbook/postmortem-culture/) - what each drill's findings feed
