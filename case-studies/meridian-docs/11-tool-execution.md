# Controlled tool execution - Meridian assistant

Reviewed 2026-12-26. The implemented gate; see `propose_tool` in
[assistant.py](../../portfolio/case-study-meridian/meridian/assistant.py) and the fuller teaching gateway at
[mcp_style_tool_gateway.py](../../engineering/integrations/mcp_style_tool_gateway.py).

## The dual-key rule

A model or a user proposing a tool call carries no authority. The gate checks
the CALLER's role: anonymous callers are denied everything; read tools need an
assigned role; high-effect tools (cancel shipment, rebook pickup) need the
restricted scope and a recorded human approval. The proposal is evidence of
intent, never permission.

## Verdict table (implemented and tested)

| Tool class | Anonymous | Agent | Supervisor |
|---|---|---|---|
| Read (lookup shipment) | denied | executed | executed |
| Write (update note) | denied | executed | executed |
| High-effect (cancel, rebook) | denied | denied or needs approval | needs approval |

Every verdict is audited: executed, denied, and needs-approval are all records
with caller, tool, and reason.

## The approval path

needs_approval is not a softer denial. The record names the tool and the
caller; the approval arrives out of band (a supervisor clicking in the ops
console, in a real deployment) and is its own audit record. Teaching
implementation records the gate verdicts; the console is deliberately out of
scope, and the improvement backlog lists it.

## Injection stance

Tool calls whose arguments were lifted verbatim from retrieved document text
are the prompt-injection class this design resists structurally: even a fully
injected proposal still faces the caller's role check, the scope check, and
the approval requirement. The defense is not detection cleverness; it is that
the document never had authority to begin with.
