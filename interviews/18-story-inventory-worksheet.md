# Story inventory worksheet

Evidence status, reviewed 2026-11-29: the worksheet and prompts below are authored preparation material. The story slots are designed to surface your own events and measurements; nothing here supplies stories for you, because a borrowed story fails the first follow-up question in a real behavioral round.

This file is for candidates building the story bank that behavioral rounds, hiring manager screens, and debriefs all draw from. You get the worksheet method, eight story slots with prompts to fill them from your own work, a calibration table, and a pressure-test protocol. The [preparation schedule](13-interview-prep-schedule.md) schedules this work in week one because everything else in a loop leans on it: stories carry the ownership, agency, composure, and honest-uncertainty signals from [selection signals](10-selection-signals-and-rubrics.md), and a missing story cannot be improvised at interview velocity.

## The worksheet method

Build the inventory in writing, in three passes, on one page per story. Do not polish first; inventory, then pressure-test, then compress.

- Pass one, inventory - write one line per candidate story: the situation in a clause, the constraint that made it hard, and the number it produced if any. Fill all eight slots before deepening any of them; the point of the inventory is coverage, because you cannot predict which slot a round will probe.
- Pass two, structure - expand each story into the five beats: situation, tension, your actions, measured result, prevention. The [STAR+P structure](05-behavioral.md) defines the beats; the prevention beat is the one that separates senior candidates and the one drafts most often lack.
- Pass three, calibrate - run each story against the calibration table below, cut to six, and rehearse aloud with a timer. Three minutes per story is the ceiling; most rounds want two.

A note on numbers: a measured result is a number with a basis - where it came from, how it was computed, who observed it. An estimated result is a number with a stated basis and the word estimate attached. Both are usable in interviews; the failure mode is a number with no basis, which collapses under the follow-up "how was that measured?" and takes the honest-uncertainty signal down with it.

## The eight slots

Fill each slot from your own work; where a slot has no real story, write the gap down and plan the project that fills it, because the gap is also a [self-assessment](10-selection-signals-and-rubrics.md) finding:

1. Inherited failure - a production problem in a system you did not build, which you diagnosed and stabilized. Prompt: what did you find in the logs first, and what changed permanently afterward?
2. Contradiction - two stakeholders with incompatible requirements. Prompt: what did you build that satisfied the real constraint under both, and who signed off?
3. Saying no - a request you declined or reshaped. Prompt: what was the business driver, and what was the audit-ready alternative you offered instead?
4. Ambiguity - work that started with no specification. Prompt: what did you assume out loud, and what did the first thin slice look like?
5. Handover - a system you left in someone else's care. Prompt: what did the runbook contain, and what happened sixty days later?
6. Measured outcome - work with a before-and-after number. Prompt: how was the baseline measured, and by whom?
7. Failure you caused - a defect or decision that was yours. Prompt: what did it cost, and what invariant now prevents it?
8. Cross-boundary translation - a moment you explained a technical limit to a non-technical audience. Prompt: what was the customer's operational risk framing, not your technical one?

## Calibration table

Score each drafted story once against five checks. A story that fails any check is a draft, not inventory:

| Check | Passes when | Fails when |
|---|---|---|
| Personal agency | Every action beat starts with what you did | The story is a chronology of what the team did |
| Measured or labeled result | The number has a stated basis or is labeled an estimate | Numbers float free of measurement |
| Prevention beat | Something permanent changed - a test, a contract, a runbook | The story ends at the fix |
| Constraint reality | A real constraint made it hard - freeze, hostile party, legacy box | The story is a routine delivery narrated heroically |
| Follow-up survival | The chain holds for four probes | The second question breaks it |

Stories that fail the same check twice point at a skill gap, not a writing gap: no prevention beat anywhere means systematization is the habit to build on the next project, and unmeasured results everywhere means measurement is. The [learning paths](../learning-paths/README.md) exist for exactly this transition; a story bank is also a diagnosis.

## The pressure-test protocol

Before a story enters the final six, run it against four probes, the same ones interviewers use, from [behavioral rounds](05-behavioral.md) and the [behavioral transcript](12-mock-interview-transcripts.md):

1. "What did you personally decide?" - the story must contain a decision, not just participation.
2. "How was that number measured?" - the basis, stated calmly, with the word estimate where it belongs.
3. "What happened after handover?" - sixty-day-later reality, including "I do not know, I left before that" when true, followed by what you changed to make the answer knowable.
4. "What would you do differently?" - one specific change, not a lesson-learned generality.

Rehearse the surviving six aloud, timed, recorded. Then stop adding stories. An inventory of six stories that each survive four probes outperforms an inventory of twenty that might not survive one, because rounds drill rather than sample, and depth is what gets scored.

## Story bank maintenance

A story bank decays: numbers lose their basis, prevention beats lose their owners, and the strongest story gets polished into a performance that collapses under one new follow-up. Maintenance is a monthly pass, not a rewrite:

- Refresh the numbers - re-derive each measured result from its source once a quarter; a story whose basis cannot be re-derived gets the number removed or relabeled as an estimate.
- Check the owners - the prevention beat names who owns the change now; when that person changes roles, update the story, because "the on-call rotation owns it" is an answer that survives and "Sarah owns it" is one that ages.
- Rotate the rehearsal - the six stories each get one recorded rehearsal per quarter; the story you have told most often is the one most due, because polish drifts toward performance.
- Add the new material - each new engagement should contribute one story candidate to the inventory within two weeks of its incident; delayed capture loses the constraint details that make stories credible.

The [weekly drill log](templates/weekly-drill-log-template.md) tracks the axis; this pass tracks the artifacts. Two hours a month keeps a six-story bank interview-ready indefinitely, which is cheaper than rebuilding it under a scheduled loop.

## Related documents

- [Behavioral rounds](05-behavioral.md) - the STAR+P structure and follow-up probes this worksheet feeds
- [Selection signals and scorecards](10-selection-signals-and-rubrics.md) - the signals stories must carry
- [Mock interview transcripts](12-mock-interview-transcripts.md) - what a finished story sounds like under follow-up
- [Preparation schedule](13-interview-prep-schedule.md) - when to build the inventory

## Further reading

- [Om Bharatiya FDE interview guide](https://github.com/ombharatiya/AI-Engineer-Interview-Questions/blob/main/15-role-guides/forward-deployed-engineer.md) - practitioner behavioral prompts to test slot coverage
