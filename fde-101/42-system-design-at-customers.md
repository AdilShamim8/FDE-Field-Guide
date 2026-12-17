# Lesson 42 - System design at the customer boundary

This lesson is for people preparing for FDE design rounds. You get how the interview version differs from the textbook.

## The plain version

Textbook system design optimizes for scale; FDE design rounds optimize for fit - fitting a solution into a customer's existing systems, security model, and timeline. Expect the interviewer to add constraints mid-exercise (the data cannot leave the country; the team has no Kubernetes; the rollout must be phased by business unit). The guide's system-design section covers constrained architecture and decision records; the case-study section contains clearly identified design exercises in exactly this format. The winning move is not the cleverest architecture - it is the architecture that names its tradeoffs against the stated constraints.

## In your work

Take any system you built and write the one-page decision record: what you chose, what you rejected, and which constraint drove each rejection. That document is the take-home artifact design rounds reward.

## Related documents

- [Lesson 41](41-empathy-under-constraints.md) - the previous lesson in the course
- [Lesson 43](43-the-anthropic-path.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses
- [System design](../system-design/README.md) - constrained architecture and decisions
- [Case studies](../case-studies/README.md) - design exercises in the interview format

## Further reading

- [What FDE means at OpenAI](https://openai.com/index/forward-deployed-engineering-means/) - integration and architecture translation in the vendor's own FDE publication, 2026-10-22
- [Ramp Builders: Forward Deployed Engineering](https://builders.ramp.com/post/forward-deployed-engineering) - practitioner lessons on fitting systems into customer reality, 2025-08-05

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
