# Lesson 42 - System design at the customer boundary

This lesson is for people preparing for FDE design rounds. You get how the interview version differs from the textbook.

## The plain version

Textbook system design optimizes for scale; FDE design rounds optimize for fit - fitting a solution into a customer's existing systems, security model, and timeline. Expect the interviewer to add constraints mid-exercise (the data cannot leave the country; the team has no Kubernetes; the rollout must be phased by business unit). The guide's system-design section covers constrained architecture and decision records; the case-study section contains clearly identified design exercises in exactly this format. The winning move is not the cleverest architecture - it is the architecture that names its tradeoffs against the stated constraints.

## In your work

Take any system you built and write the one-page decision record: what you chose, what you rejected, and which constraint drove each rejection. That document is the take-home artifact design rounds reward.
