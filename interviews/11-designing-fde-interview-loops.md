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

## Related documents

- [Interview process](01-interview-process.md) - the candidate-side view of the standard loop and its stages
- [Selection signals and scorecards](10-selection-signals-and-rubrics.md) - the signal taxonomy each round should map to
- [Customer scenarios](04-customer-scenarios.md) - scenario bank and scoring rubrics to adapt for the scenario round
- [Behavioral rounds](05-behavioral.md) - STAR+P structure and the signals behavioral probes should surface
- [Coding and technical rounds](02-coding-and-technical.md) - practical exercise formats that fit the role

## Further reading

- [Anthropic FDE job description](https://job-boards.greenhouse.io/anthropic/jobs/5302966008) - published role expectations a loop can be mapped against
- [Nehal Vyas interview guide](https://fde.hinehal.com/blogs/fde-interview-questions) - practitioner account of what FDE loops should filter for
