# Lesson 29 - Agents: what they are and when not to build one

This lesson is for people who hear agents everywhere and cannot separate the tool from the hype. You get the plain definition and the complexity warning.

## The plain version

An agent is an LLM that decides, in a loop, which tools to call to complete a task. Anthropic's How We Build Effective Agents - Barry Zhang's 15-minute talk, verified 2026-12-11 - carries the guidance practitioners quote most: find the simplest thing that works, because composability beats complexity, and most workflows do not need agents at all. Jeff Su's 10-minute explainer gives the beginner vocabulary. The rule for FDE work: a deterministic pipeline with one LLM step beats an agent wherever the steps are known in advance.

## In your work

For your next proposed feature, write the workflow as fixed steps first, then mark the one step - if any - where the model genuinely must choose. If you marked nothing, you do not need an agent, and saying so is a senior signal.
