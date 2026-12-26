# Architecture exercises

Three design exercises in escalating enterprise difficulty, each with a worked
reference solution. The exercise states the scenario and the required outputs; the
solution applies the chapters and shows its reasoning, including what it rejected
and why. Read the exercise, produce your own outputs first, then compare.

- [Exercise 1: The email-to-SAP bridge](01-email-to-sap-bridge.md) - constraints, translation, and failure budgets
- [Exercise 2: The support assistant with permissions](02-support-assistant-permissions.md) - retrieval architecture under an RBAC boundary
- [Exercise 3: The batch window that shrank](03-batch-window-shrunk.md) - event-driven migration with delivery semantics

Worked solutions:

- [Solution 1](solutions/01-email-to-sap-solution.md)
- [Solution 2](solutions/02-support-assistant-solution.md)
- [Solution 3](solutions/03-batch-window-solution.md)

Solutions are reference answers, not canonical ones: a different defensible
architecture with stated trade-offs passes. What does not pass is an answer that
skips constraints, ignores failure modes, or claims quality without an evaluation
plan.
