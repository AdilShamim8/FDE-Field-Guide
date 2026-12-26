# MCP-style tool gateway (teaching implementation)

Reviewed 2026-12-26. The Model Context Protocol standardizes how applications
expose tools to model clients. This repository teaches the security-critical
half of that pattern with a runnable implementation: a tool gateway where every
tool call is authenticated, authorized against a role, argument-validated,
budget-bounded, and audit-logged, with human approval required for
high-effect tools. The protocol wire format is simplified for teaching; the
security architecture is the real thing.

## What it demonstrates

The dual-key guardrail from the [agents chapter](../../ai/02-agents-and-tools.md):
a model (untrusted, prompt-injectable) proposes a tool call, but execution
requires a separate, trusted authorization path keyed on the caller's identity.
The model's say-so never executes anything by itself.

## Run it

From the integrations directory:

```bash
python3 -m pytest tests/test_mcp_gateway.py -q
python3 mcp_style_tool_gateway.py --demo
```

The demo runs a scripted session: an agent proposes a read (executed), a
proposal to delete a document (blocked: high-effect tool without approval), and
a prompt-injected proposal from a document body (blocked: the injection tried
to call a tool the caller cannot authorize).

## Scope and honesty

This implementation has never spoken to a real MCP client or server. It
implements the authorization, validation, budget, and audit semantics the
[protocol documentation](https://modelcontextprotocol.io/) describes, as a
teaching artifact. The repository's production boundaries in
[AUDIT.md](../../AUDIT.md) are unchanged by it.
