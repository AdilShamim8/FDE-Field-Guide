# Work in progress

Reviewed 2026-10-09. The [audit](../AUDIT.md) distinguishes corrected local defects from work required before making production or customer-quality claims. Contributions should follow [evidence discipline](../STYLING.md) and provide reproducible artifacts.

## Required production work

- Authenticate caller and tenant identity; authorize every intake, review, and feedback action. Role headers in the reference are caller declarations.
- Replace process-local queues and replay state with durable, tenant-isolated transactions; prove behavior across restarts and multiple workers.
- Bound request bytes, queue growth, retention, and downstream tool effects; collect privacy-reviewed telemetry.
- Acquire a permissioned, representative, independently annotated holdout. The 25 known legacy fixtures are regression checks, not customer evaluation evidence.
- Exercise backup restoration, failure injection, operator rollback, load, and cost under a declared workload. Set objectives with the customer before promotion.

## Evidence still needed

- Interview event artifacts and permission before presenting company question usage or verbatim transcripts.
- Practitioner deployment reports, architecture artifacts, and outcome measurements before publishing manufacturing or other customer success claims.
- Current salary surveys and posting captures with defined coverage, observation windows, and deduplication.
- Dataset-specific permissions and retention review before redistributing raw text. The current market snapshot distributes factual metadata; the CFPB sample excludes narratives.

## Expansion opportunities

International deployment and residency, engagement pricing and margin measurement, scope negotiation, and domain-specific operational playbooks remain useful topics. Staffing and hiring now have authored interviewer-side material in [designing FDE loops](../interviews/11-designing-fde-interview-loops.md), extended by an interviewer probe bank in that chapter and the mock loop scorecard template; treat them as practice frameworks rather than verified employer processes. Prefer documented cases and measured trade-offs over invented customer stories.

## Related documents

- [Expert practicum](../learning-paths/expert-fde-practicum.md) - reviewable delivery gates
- [Reference project](../portfolio/reference-project/README.md) - implemented local behavior
- [Source ledger](../research/source_checks_2026-10-09.json) - dated checks and failed retrievals
- [Interview selection expansion review](../research/interview_expansion_review_2026-11-29.md) - scope and checks for the 2026-11-29 additions

## FDE 101 course wave (2026-12-11)

The new [fde-101/](../fde-101/README.md) course adds 77 lessons plus an index, verified against live sources on 2026-12-11 (see the [research note](../research/fde101_review_2026-12-11.md)). Open items: the video catalog should be re-verified before any major reuse; job-posting facts age fastest; the capstone has no automated grader by design.

## Course polish series (2026-12-17)

Follow-up fixes on top of the FDE 101 wave: the [course index](../fde-101/README.md) count corrected to 77, the duplicated sources block removed from lesson 01, lesson 66 reframed as the Part 3 close, lessons 42 and 62 given their intended sources, next-lesson navigation added to every lesson, and the site navigation, entry-point grid, and review date updated to expose the course. Open item: the full Website V2 (PR 03 in the task plan) remains future work; these commits only surface the course within the existing design.


## Academy follow-ups (2026-12-26)

Remaining work the 2026-12-26 mission verified but did not complete:

- Website V2 (unchanged from the previous wave): lesson-level site
  navigation, site-wide search beyond topic cards (gap I3), and deeper
  course browsing remain future work; this mission added the 77-lesson
  progress tracker, the payback calculator, and the tools grid within the
  existing design.
- A dedicated Meridian exercise set (gap E2 remainder): scripted failure
  injections a learner runs against the case-study code, in the format of
  the incident drill.
- Production hardening items are unchanged from Required production work
  above; nothing in the academy mission changes that boundary.
