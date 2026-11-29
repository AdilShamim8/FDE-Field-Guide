# Interview selection expansion review - 2026-11-29

This review records the interview-selection expansion of the FDE Field Guide: what was added, what evidence status it carries, and which checks were executed. It follows the dated review pattern of the [beginner curriculum review](beginner_review_2026-10-11.md) and does not certify external sources.

## Scope of the expansion

Ten new chapters were added to `interviews/`: recruiter and hiring manager screens (09), selection signals and scorecards (10), designing FDE interview loops from the interviewer side (11), mock interview transcripts including a debrief (12), a four-week preparation schedule (13), company and role research (14), offer evaluation and negotiation practice (15), follow-up and rejection analysis (16), a solo practice drill bank (17), and a story inventory worksheet (18). The question dataset grew from 17 to 37 authored practice records, and the question bank gained a screening-and-loop-navigation section plus two deep playbooks. Two learning routes were added (`from-sre-platform-engineer.md`, `from-support-engineer.md`), the communication chapter regained demo, decision-record, and probabilistic-explanation sections, the glossary grew by 25 terms, troubleshooting gained authentication, security, database, and concurrency failure modes, and deployment gained a disaster-recovery and restore-drill chapter.

## Evidence status

All new interview material is authored practice content: no company interview records, transcripts, or approved rubrics were introduced, and the twenty new dataset records declare no company attribution in `tested_at`. Employer loop descriptions remain pattern-level statements attributed to published practitioner guides. Stale claims found during the expansion review were withdrawn or relabeled: Vaayu-derived savings figures in `ai/`, unsupported funnel percentages in `job-market/`, the ETISE production-economics framing in `deployment/`, and test-count and engine labels in `ai/`, `resources/`, `portfolio/`, and `AWESOME.md`.

## Verification performed

Every step was committed and pushed individually to `main`. Before each push the local link checker ran against tracked files with zero failures, and every dataset-touching step additionally ran `validate_dataset.py` and `ten_pass_verification.py` locally, both passing at 37 records. No new executable Python was added, so the pytest suites are unaffected in content; CI continues to run the full suite on each push. No external source was fetched during the expansion.

## Remaining work

The dataset's predictive validity remains unmeasured, the interviewer-side guide is an authored framework rather than an observed process, and the work-in-progress items on durable state, authenticated identity, and independently labeled evaluation data are untouched by this expansion. International market coverage and engagement pricing remain open expansion topics.

## Related documents

- [Interview collection](../interviews/README.md) - the expanded section
- [Dataset status](../interviews/dataset/README.md) - the attribution contract for the new records
- [Audit](../AUDIT.md) - the prior evidence review this expansion respects
- [Beginner curriculum review](beginner_review_2026-10-11.md) - the pattern this document follows
