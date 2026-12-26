# Human approval workflow - Meridian assistant

Reviewed 2026-12-26. Synthetic scenario; the implemented verdicts are in
[assistant.py](../../portfolio/case-study-meridian/meridian/assistant.py), the design rationale here.

## What needs a human

- High-effect tool calls: cancel shipment, rebook pickup. Both change real
  operational state; both are one click away from a costly mistake at 40-agent
  scale.
- Restricted-scope questions where the supervisor takes over the conversation
  entirely (the human IS the approval - the assistant declines and routes).

## What deliberately does not

- Reads and note-writes: approval fatigue destroys the boundary. If everything
  needs approval, approvals become reflexive, and the high-effect gate loses
  meaning. The requirements (R8) keep the approval set minimal and stable.

## The record

Approval is an audit record: who approved, what, when, linked to the proposal
record. The compliance officer's review is a chain-walk over these pairs. A
teaching simplification: this implementation records needs_approval and
executed verdicts; the out-of-band approval console is backlog, and the
approval record is the reason the console cannot be optional in production.

## Design rule

The approver must be someone other than the caller when the effect is
high; self-approval is not approval. In the synthetic scenario the supervisor
approves agent proposals. The gate does not enforce distinct-person approval
yet - it is listed as a production requirement, honestly, in the backlog.
