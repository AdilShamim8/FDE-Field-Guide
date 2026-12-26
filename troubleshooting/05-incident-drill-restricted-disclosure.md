# Incident drill: the restricted-content disclosure

Reviewed 2026-12-26. A scripted drill for a synthetic but realistic incident, in
the format the [debugging methodology](01-debugging-methodology.md)
teaches. Run it as a tabletop: one person plays the incident commander, one
the on-call engineer, one the compliance officer. Times below are drill
targets, not measurements.

## Scenario

14:02. A contact-center agent reports that yesterday, while logged in as a
supervisor covering a break, they asked the assistant a claims question and
the answer was visible on screen when two other agents walked past. The
restricted content itself stayed within policy - the supervisor was
authorized - but the display happened in an open area.

## Timeline rules

- T0 is the report, not the event. The event is 18 hours old; the drill
  starts at discovery.
- Every action gets a timestamp and an owner on the drill log.
- The drill commander injects complications at marked points.

## Drill script

1. T+0 to T+5, declare and assemble. On-call acknowledges, opens the channel,
   names the incident commander, writes the one-line status. The compliance
   officer joins; restricted-content involvement is declared at T+5, which
   changes the severity.
2. T+5 to T+15, contain. Pull the audit trail: who asked what, when, under
   which role, with which citations. Verify the chain. Confirm the restricted
   answer went only to an authorized caller (the drill commander confirms
   this from the audit records). Containment is display hygiene: the
   terminal lock policy, not a code change.
3. T+15 to T+30, communicate. The compliance officer drafts the
   notification: what was visible, to whom, for how long. The drill injects:
   a second agent says they also saw the screen. The notification scope
   widens; the commander updates the status line instead of arguing.
4. T+30 to T+45, decide and act. Was the control at fault, or the process?
   The assistant behaved per its boundary (audit proves it); the finding is
   an operational one - shared workstations need screen-lock discipline and
   supervisors should not field restricted questions in open areas. The
   action items: a screen-lock policy reminder, a supervisor coverage
   protocol, and a review of whether restricted questions need a dedicated
   room or window.
5. T+45 to T+60, close and record. The post-incident review writes the
   timeline from the drill log, the root cause (process, not control), the
   corrective actions with owners and dates, and files it against the
   engagement record.

## Grading the drill

The pass bar is procedural: declaration within 5 minutes, containment
verified from the audit trail (not from memory), the compliance notification
drafted inside the window, and the post-incident review filed with owners.
The failure the drill is built to catch: treating an authorized disclosure
displayed carelessly as a non-incident and skipping the record. The audit
trail exists so the question of who saw what is answered from evidence, not
recollection.

## Evidence note

All times are drill targets. The audit-trail operations in this drill are
real: [audit_log.py](../portfolio/case-study-meridian/meridian/audit_log.py)
provides the tail, verify, and redaction behavior the containment step relies
on.
