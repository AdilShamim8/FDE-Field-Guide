# Designing FDE interview loops

Evidence status, reviewed 2026-11-29: the loop design, calibration, and debrief mechanics below are an authored framework informed by published hiring guides and this repository's practice rubrics. No employer reviewed or approved this design, and it is published for interviewers and hiring managers preparing their own loops, not as a claim about any company's process.

This file is for engineers and hiring managers who interview Forward Deployed Engineer candidates and need a defensible loop. You get design principles that map rounds to the signals the role actually requires, round-by-round guidance for the four standard rounds, a calibration and debrief protocol that survives disagreement, and fairness rules that keep the loop measuring the job rather than the interviewer's taste. Candidates should also read it: knowing how a loop is built is the fastest way to stop fearing it.

## Why loop design matters

An FDE loop that copies a generic software engineering loop measures the wrong things and rejects strong field engineers for irrelevant reasons. Published practitioner accounts converge on the same observation: the role selects for customer-facing technical execution under enterprise constraints, and most rejections come from archetypes a well-built loop should surface early and a badly-built loop surfaces late or never - the strong coder who cannot ask a question, the polished talker whose code does not run, the consultant who cannot ship. The archetype taxonomy in [the interview process](01-interview-process.md) describes the candidate-side version of the same problem.

A loop is an instrument, and instruments drift. Interviewers calibrate to the last candidate they saw, to their own background, or to charisma. The defenses are structural: rounds with explicit signals, written scorecards filled before discussion, independent scoring before debrief, and a decision rule that requires a floor on every axis. Everything in this file reduces to those four defenses.

## Design principles

We recommend five principles, each traceable to a failure it prevents:

- Map every round to a signal, and every signal to a round - if a round does not clearly score one of the axes in [selection signals](10-selection-signals-and-rubrics.md), delete it or reassign it. Rounds without a signal become taste contests.
- Every axis has a floor - design the loop so each axis is scored by at least one round with pass/fail stakes. Averaging across axes hides exactly the deficits that surface later in a customer room.
- Timebox against the job, not the puzzle - the coding round should reward the ninety-minute shape of real FDE work: messy input, a working path, hardening, a narration of remaining debt. Trivia and algorithmic puzzles under artificial time pressure measure preparation for interviews, not preparation for deployments.
- Use the same scenarios you actually deploy into - scenario rounds built from your real engagement patterns (audit pressure, ops handover refusal, scope creep before a steering committee) measure transfer directly. Invented logic puzzles measure nothing but novelty tolerance.
- Write the rubric before the first candidate - scoring criteria invented during a debrief are post-hoc justifications. The practice rubrics in this collection ([customer scenarios](04-customer-scenarios.md), [take-homes](06-take-homes.md)) are starting points to adapt, not standards to certify.

## Designing each round

Four rounds cover the standard loop. Each entry gives the round's job, a timebox that works, probes that produce signal, and probes that produce noise.

- Coding round (45-60 minutes, shared editor) - job: score defensive engineering depth and narration quality. Strong probes: parse a malformed export and report defect counts; add a retry with backoff to a client; extend a small service with a validation boundary. Noise to avoid: algorithmic puzzles with a single memorized answer, take-home-scale problems compressed into a live hour, and any problem whose difficulty is trivia (library call signatures, editor speed). Score what the [coding chapter](02-coding-and-technical.md) scores: constraint narration before typing, happy path then hardening, executed tests, and an honest account of remaining production debt.
- System design round (45-60 minutes, whiteboard or doc) - job: score deployment realism and trade-off articulation. Strong prompts are constrained: a two-person ops team, a zero-egress requirement, an audit deadline, a legacy system of record. The [design chapter](03-system-design.md) provides the candidate-side cadence; the interviewer's job is to score constraint discovery before architecture and to push one layer deep (permission inheritance, rollback story, capacity arithmetic) rather than breadth-first box-drawing. Scale theater is a no-hire signal, and so is a candidate who never asks who operates the system.
- Customer scenario round (45-60 minutes, role-play) - job: score composure, discovery instinct, and boundary discipline under a hostile persona. Use one scenario with escalating pressure rather than three shallow ones, and hold the persona: interruption, deadline pressure, a request to bypass a control. Score against the six dimensions in [customer scenarios](04-customer-scenarios.md); the strongest single signal is a candidate who becomes more structured as pressure rises. Noise to avoid: personal-stress theater that measures resilience to rudeness rather than to stakeholder pressure, and scenarios requiring knowledge of the interviewer's own product stack.
- Behavioral round (45-60 minutes, one or two interviewers) - job: score ownership, agency, and honest uncertainty. Pick one story and drill multi-turn follow-ups until you can see what the candidate personally decided - the [behavioral chapter](05-behavioral.md) describes the probes. Watch the prevention beat: engineers who end stories with the permanent change they made are demonstrating the habit that keeps customer systems healthy after handover.

## Calibration and the debrief

Independent scoring before discussion is the whole defense against anchoring. Scorecards are filled per round, privately, before any debrief conversation, and each scorecard entry cites observed evidence (what the candidate said or did) rather than adjectives. "Struggled" is not evidence; "agreed to the go-live date twice before recalling the security review" is.

Run the debrief as evidence review, not advocacy:

1. Each interviewer reads their scores and evidence, in round order, uninterrupted.
2. Discrepancies between rounds on the same axis are investigated first - if the coding round and the take-home disagree on engineering depth, one measurement is wrong, and finding which one is more important than averaging them.
3. The decision rule applies last: floor check on every axis, then strong hire / hire / no hire. The band structure in [take-homes](06-take-homes.md) is a workable model for converting round evidence into an outcome.
4. Record the decision and its evidence the same day. Memory of an interview decays fast, and the record is what a future calibration session compares against.

Calibrate the loop itself on a cadence: review the last cohort of decisions, look for rounds that never changed an outcome (candidates passed or failed them predictably from other rounds), and either fix those rounds or remove them. A round that adds no decision value costs candidates time and the company signal.

## Fairness and hygiene rules

These rules keep the loop measuring the job. Several are also legal hygiene in most jurisdictions; treat the local employment rules as the binding version and this list as the floor.

- Same prompts, same order, for every candidate in a requisition - improvised questions produce improvised comparisons. Improvise follow-ups, not the base prompt.
- No questions about family, age, health, origin, or other protected characteristics - none of them predict field performance, and all of them create liability. If a candidate volunteers such information, do not write it into the scorecard.
- Score evidence, not accent, confidence, or polish - FDE loops specifically over-weight "executive presence" and can thereby filter out engineers who communicate precisely but quietly. The role needs precision under pressure; polish is a separate, cheaper skill.
- Accommodate without penalty - extra time, screen readers, or interpreter support changes the measurement conditions, not the construct. Say yes and keep the same bar.
- Write feedback you would show the candidate - the discipline improves the evidence quality and the writing simultaneously.
- Reuse scenarios only as long as they stay unpublished - leaked scenario banks convert your loop into a memory test. Rotate prompts from a written bank with dates.

One structural rule closes the loop back to staffing: the interviewer who designs a round should also sit in it occasionally. Designing the customer scenario round from the [scenario bank](04-customer-scenarios.md) and then never running it is how scenario rounds drift into theater; running your own rounds is how the bank stays honest.

## A probe bank for interviewers

Follow-up probes do the real scoring in every round; the base prompt only opens the door. This bank pairs each signal from [selection signals](10-selection-signals-and-rubrics.md) with the probes that surface it and the answer that should end the probing:

- Agency under ambiguity - "what did you assume, and what did you do when the assumption broke?" A hire answer names the assumption out loud at the time; a no-hire answer describes waiting for clarification.
- Ownership at the boundary - "whose code was failing, and what did you change permanently?" The probe ends when a system-level change with an owner appears; it never ends at "I fixed it that night".
- Defensive engineering depth - "what happens on malformed input?" then, whatever they say, "show me". The second probe is the round; a narrated ledger with bounded categories is the hire answer.
- Deployment realism - "who operates this at 3am, and what do they need to know?" The hire answer describes a person, a runbook section, and a drill.
- Composure - interrupt a mid-flow answer with a contradictory fact and watch the first sentence. The hire answer incorporates the fact; the no-hire answer defends against it.
- Honest uncertainty - ask for a number nobody has: "what is your error budget on this?" The hire answer is an estimate, labeled, with a basis; the no-hire answer is confidence.

The bank's operating rule: probes are improvised, base prompts are not, and every probe should be one that produces evidence you would show the candidate. Writing the probe down before the debrief is what makes the scorecard defensible.

## Related documents

- [Interview process](01-interview-process.md) - the candidate-side view of the standard loop and its stages
- [Selection signals and scorecards](10-selection-signals-and-rubrics.md) - the signal taxonomy each round should map to
- [Customer scenarios](04-customer-scenarios.md) - scenario bank and scoring rubrics to adapt for the scenario round
- [Behavioral rounds](05-behavioral.md) - STAR+P structure and the signals behavioral probes should surface
- [Coding and technical rounds](02-coding-and-technical.md) - practical exercise formats that fit the role

## Further reading

- [Anthropic FDE job description](https://job-boards.greenhouse.io/anthropic/jobs/5302966008) - published role expectations a loop can be mapped against
- [Nehal Vyas interview guide](https://fde.hinehal.com/blogs/fde-interview-questions) - practitioner account of what FDE loops should filter for
