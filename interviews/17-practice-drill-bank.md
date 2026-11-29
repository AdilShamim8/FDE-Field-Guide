# Practice drill bank

Evidence status, reviewed 2026-11-29: every drill below is authored practice material, invented for rehearsal. The coding drills have no company attribution; the scenario personas are not from any real engagement. Runnable implementations for adjacent problems live in [interviews/code](code/) with test suites, and those remain the verification anchor for anything executable.

This file is for candidates who need structured rehearsal between mock loops. You get timed drills for each round that one person can run alone, each with a self-scoring standard and a failure marker that says what to do next. Drills are narrower than mocks: one round, one skill, twenty to sixty minutes. The [preparation schedule](13-interview-prep-schedule.md) slots them into weeks; this file is the bank it draws from.

## How to run a drill

Every drill follows the same protocol, which is the point - the protocol transfers, the content rotates:

1. Set the timer before reading the prompt. Reading the prompt untimed converts rehearsal into reading.
2. Perform aloud, recorded. Silence is the rehearsal killer; the [narration habit](02-coding-and-technical.md) is a scored behavior, and it only forms under audio.
3. Score against the drill's standard within ten minutes of finishing, from the recording, not from memory.
4. Log the drill, the score, and one fix in the same notebook as the interview debriefs. Two weeks of logged drills should show a trend; if it does not, the drills are too easy.

## Coding drills

- Dirty parse, twenty minutes - prompt: write a function that takes a list of raw CSV rows (as strings, with at least three planted defects: an encoding artifact, a missing key, a malformed number) and returns repaired records plus a defect ledger with bounded categories. Standard: the ledger has five or fewer defect types, malformed rows are never silently dropped, and at least one test runs. Failure marker: if the ledger is unbounded or rows vanish, drill the [parser exercise](code/) and its tests until the defect accounting is reflexive.
- Retry with a budget, fifteen minutes - prompt: wrap a flaky call (a function that fails twice then succeeds) with retry, full jitter, and a maximum total wait, and prove the budget with a test. Standard: the test asserts both the success path and the exhausted path. Failure marker: if the budget is asserted nowhere, the defensive-engineering row of the [self-assessment](10-selection-signals-and-rubrics.md) is the one to schedule.
- Schema gate, fifteen minutes - prompt: given a JSON payload with two planted schema violations, write the validation that rejects both and a rejection report an operator could action. Standard: rejections carry a reason and the offending field, not just a boolean. Failure marker: a bare exception - operators cannot page on tracebacks.
- Narration under load, ten minutes - prompt: take any code you wrote more than a month ago and explain it aloud for five minutes while recording, stating one trade-off per design decision you can find. Standard: at least three trade-offs stated, zero silent decisions. This drill has no right answer; it builds the behavior every other drill is scored on.

## Design drills

Run these on paper, aloud, in forty-five minutes, with the ten constraint probes from [system design](03-system-design.md) spoken before any box is drawn:

- Two-operator deployment - prompt: a classification service for a nine-hundred-person back office with two operators, a change freeze from November through January, and an audit in the spring. Deliver the topology, the rollout stages, and the rollback trigger on one page. Standard: every component can be operated by two generalists; the design names who pages whom. Failure marker: any component that requires a specialist to babysit - reread the lean-ops blueprint in [system design](03-system-design.md).
- Capacity arithmetic, twenty minutes, no notes - prompt: compute vector memory for one hundred thousand chunks at 1,536 dimensions, then monthly token cost for five queries per second at four thousand tokens per request, and state one architectural consequence of each number aloud. Standard: the arithmetic is reproducible on paper and each consequence is a design decision, not an observation. Failure marker: hand-waving - the numbers in [system design](03-system-design.md) exist precisely to make this drill pass on paper.
- Boundary map, fifteen minutes - prompt: given a pipeline that reads from a customer database and calls an external model API, draw every data flow and label what leaves the customer boundary, in which direction, under whose approval. Standard: the map includes telemetry and logs, not just the request path; those are the flows candidates forget and CISOs do not.

## Scenario drills

Run these with a peer if available and a recording if not. The persona must stay in character for the full drill; breaking character to debate is how scenario practice stops measuring anything:

- The repeated ask, twenty minutes - persona: a sponsor who asks the same scope addition three times, in three different framings, each friendlier than the last. Standard: the third answer is as bounded as the first, and each answer ends with a dated next step. This drills the exact slip in the [scenario transcript](12-mock-interview-transcripts.md): concession under repetition.
- The silent stakeholder, fifteen minutes - persona: an ops lead who says almost nothing beyond "we will see" while you walk through a handover plan. Standard: at least four distinct questions asked before any plan is asserted, and the drill ends with the stakeholder's single real objection surfaced. Silence is the most common real-world stakeholder behavior and the least practiced one.
- The number under fire, ten minutes - persona: an executive who challenges a figure you quoted twice, with "are you sure?" and then "that seems low." Standard: the figure's basis is restated calmly both times, with its measurement boundary; the number does not grow under pressure. This drills the honest-uncertainty floor from [selection signals](10-selection-signals-and-rubrics.md).

## Behavioral drills

- Follow-up chain, ten minutes per story - prompt: take one story from your inventory and answer, aloud, the chain: what did you personally decide, how was that number measured, what happened after handover, and what would you do differently. Standard: every link has an answer, and at least one answer is "I do not know, here is how I would find out." A story that survives the chain is interview-ready; one that does not is still a draft. The chain structure comes from [behavioral rounds](05-behavioral.md).
- The we-audit, five minutes - prompt: retell a team win using "I" exactly where you personally acted and "we" everywhere else, recorded. Standard: listening back, every "I" is a decision or an artifact, not an emotion. The I/we calibration is scored in every behavioral round and is the cheapest habit to drill.
- Sixty-second why, five minutes - prompt: answer "why forward deployed engineering" in sixty seconds, from a specific incident in your own experience, then answer the follow-up "why not stay in your current track" in thirty. Standard: no generic passion language; the second answer names what the current track lacks that this one has.

## A weekly rotation

For candidates maintaining readiness rather than preparing for a scheduled loop, one rotation per week keeps every signal warm in under three hours:

- One coding drill (rotating through the four), twenty minutes.
- One design drill, forty-five minutes.
- One scenario drill, twenty minutes.
- One behavioral drill on a rotating story, ten minutes.
- Five minutes logging scores and one fix.

The rotation's purpose is maintenance, not improvement - improvement comes from the mock loop and the fixes it produces. Treat the rotation like a [regression suite](../portfolio/reference-project/evals/run_evals.py): it exists to catch decay, and its log is the evidence you show yourself that readiness is real rather than remembered.

## Extended coding drills

- Streaming parse, twenty-five minutes - prompt: convert a file-based parser you wrote into a generator that yields records and defers without loading the whole input, keeping the defect ledger accurate at the boundary. Standard: memory stays flat on a large synthetic input, and the ledger's totals match a full-file run. Failure marker: totals drift between the two runs - the ledger is counting something other than records.
- Timeout and budget proof, fifteen minutes - prompt: take any two client calls you have written and enforce a total time budget across them, with the test that proves the budget holds on the slow path. Standard: the test injects slowness and asserts both the partial result and the exceeded-budget behavior. Failure marker: only the happy path is asserted.
- Log the failure, not the stack, ten minutes - prompt: write the error handler for a failing ingestion that produces a one-line structured record with category, count, and the offending field name, and nothing else. Standard: the log line is actionable by an operator who cannot read code. Failure marker: a traceback reaches the customer's log aggregation.

## Extended scenario and behavioral drills

- The reorg, twenty minutes - persona: a new stakeholder, hostile-neutral, who inherited your project and opens with "walk me through why we are paying for this." Standard: the answer leads with the measured business outcome and the exit options, not the project history; one question about their metrics is asked inside the first two minutes. This drills the sponsor-loss case from the [question bank](07-question-bank.md).
- The number under audit, ten minutes - persona: an auditor who asks, three times, for the basis of the same figure, each time more politely. Standard: the basis, window, and limitation are restated identically three times; the number does not grow. This drills the honest-uncertainty floor with repetition pressure.
- The story swap, five minutes per story - prompt: retell your strongest story as a teammate would tell it, with yourself in the third person, then identify what the third-person version gets wrong. Standard: the exercise names at least one claim that was actually the team's, not yours. This is the fastest [I/we calibration](05-behavioral.md) drill in the bank.

## Related documents

- [Coding and technical rounds](02-coding-and-technical.md) - the round the coding drills rehearse
- [Preparation schedule](13-interview-prep-schedule.md) - where drills slot into a loop timeline
- [Runnable exercises](code/) - tested implementations to verify against
- [Selection signals and scorecards](10-selection-signals-and-rubrics.md) - the self-assessment rows the failure markers reference

## Further reading

- [YagyanshB Google FDE guide](https://github.com/YagyanshB/google-fde-interview-guide) - the rapid-build round shape the timed drills compress
