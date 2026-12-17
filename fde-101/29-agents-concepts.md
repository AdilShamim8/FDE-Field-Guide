# Lesson 29 - Agents: what they are and when not to build one

This lesson is for people who hear agents everywhere and cannot separate the tool from the hype. You get the plain definition and the complexity warning.

## The plain version

An agent is an LLM that decides, in a loop, which tools to call to complete a task. Anthropic's How We Build Effective Agents - Barry Zhang's 15-minute talk, verified 2026-12-11 - carries the guidance practitioners quote most: find the simplest thing that works, because composability beats complexity, and most workflows do not need agents at all. Jeff Su's 10-minute explainer gives the beginner vocabulary. The rule for FDE work: a deterministic pipeline with one LLM step beats an agent wherever the steps are known in advance.

## In your work

For your next proposed feature, write the workflow as fixed steps first, then mark the one step - if any - where the model genuinely must choose. If you marked nothing, you do not need an agent, and saying so is a senior signal.

## Related documents

- [Lesson 28](28-llm-app-basics.md) - the previous lesson in the course
- [Lesson 30](30-agent-platforms.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses

## Further reading

- [Anthropic: How We Build Effective Agents](https://www.youtube.com/watch?v=D7_ipDqhtwk) - Barry Zhang's agent-design guidance, 15 min, oEmbed-verified 2026-12-11
- [Jeff Su: AI agents clearly explained](https://www.youtube.com/watch?v=FwOTs4UxQS4) - 10-minute beginner explainer, oEmbed-verified 2026-12-11

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
