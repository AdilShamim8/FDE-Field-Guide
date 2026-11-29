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

## Related documents

- [Coding and technical rounds](02-coding-and-technical.md) - the round the coding drills rehearse
- [Preparation schedule](13-interview-prep-schedule.md) - where drills slot into a loop timeline
- [Runnable exercises](code/) - tested implementations to verify against
- [Selection signals and scorecards](10-selection-signals-and-rubrics.md) - the self-assessment rows the failure markers reference

## Further reading

- [YagyanshB Google FDE guide](https://github.com/YagyanshB/google-fde-interview-guide) - the rapid-build round shape the timed drills compress
