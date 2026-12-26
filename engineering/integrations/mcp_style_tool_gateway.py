"""MCP-style tool gateway with dual-key authorization and human approval.

Teaching implementation of the tool-execution boundary described in
ai/02-agents-and-tools.md and the MCP documentation (modelcontextprotocol.io):
- The model proposes calls; it can never execute them.
- Every proposal is checked against the CALLER's role, not the model's confidence.
- Arguments are validated against per-tool schemas before execution.
- High-effect tools require an out-of-band human approval keyed to the caller.
- Every decision is written to an append-only audit trail with a hash chain.
- A per-caller budget bounds tool effects (count and total cost weight).

The wire format is a simplified dict shape, not real MCP JSON-RPC. The security
semantics are the teaching point. Never exposed to a network in this repo.
"""

import hashlib
import json
import time
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Callable, Dict, List, Optional


class ToolEffect(Enum):
    READ = "read"
    WRITE = "write"
    HIGH = "high"          # irreversible or external side effects


class GateVerdict(Enum):
    EXECUTED = "executed"
    DENIED = "denied"
    NEEDS_APPROVAL = "needs_approval"
    APPROVED = "approved"
    BUDGET_EXCEEDED = "budget_exceeded"
    INVALID = "invalid"


@dataclass
class ToolSpec:
    name: str
    effect: ToolEffect
    arg_schema: Dict[str, str]          # arg name -> "str" | "int" | "float"
    allowed_roles: tuple
    cost_weight: int = 1
    handler: Optional[Callable] = None


@dataclass
class CallProposal:
    """What a model proposes: tool + args. Carries NO authority by itself."""
    tool: str
    args: Dict[str, Any]
    session_id: str
    provenance: str = "model"            # where the proposal text came from


class ToolGateway:
    """The trusted boundary between model proposals and real effects."""

    def __init__(self, *, approval_required_for=None, budget_default=100,
                 approver=None, clock=time.time):
        self.tools: Dict[str, ToolSpec] = {}
        self.approval_required_for = approval_required_for or {ToolEffect.HIGH}
        self.budget_default = budget_default
        self.approver = approver          # callable(caller, proposal) -> bool
        self._clock = clock
        self.audit: List[Dict[str, Any]] = []
        self._audit_prev_hash = "GENESIS"

    def register(self, spec: ToolSpec):
        self.tools[spec.name] = spec

    def set_budget(self, caller: str, budget: int):
        self._budgets = getattr(self, "_budgets", {})
        self._budgets[caller] = {"remaining": budget}

    # -- audit ---------------------------------------------------------------
    def _audit_append(self, verdict, caller, proposal, detail):
        record = {
            "ts": self._clock(),
            "verdict": verdict.value,
            "caller": caller,
            "tool": proposal.tool,
            "args": proposal.args,
            "session": proposal.session_id,
            "detail": detail,
            "prev": self._audit_prev_hash,
        }
        record["hash"] = hashlib.sha256(
            json.dumps(record, sort_keys=True).encode()).hexdigest()
        self.audit.append(record)
        self._audit_prev_hash = record["hash"]
        return record

    def verify_audit_chain(self) -> bool:
        prev = "GENESIS"
        for r in self.audit:
            expected = {k: v for k, v in r.items() if k != "hash"}
            expected["prev"] = prev
            if r["prev"] != prev or r["hash"] != hashlib.sha256(
                    json.dumps(expected, sort_keys=True).encode()).hexdigest():
                return False
            prev = r["hash"]
        return True

    # -- validation ------------------------------------------------------------
    def _validate_args(self, spec: ToolSpec, args: Dict[str, Any]):
        errors = []
        for name, kind in spec.arg_schema.items():
            if name not in args:
                errors.append(f"{name}: required")
                continue
            value = args[name]
            checks = {"str": str, "int": int, "float": (int, float)}
            if not isinstance(value, checks[kind]):
                errors.append(f"{name}: expected {kind}, got {type(value).__name__}")
        extra = set(args) - set(spec.arg_schema)
        if extra:
            errors.append(f"unknown args: {sorted(extra)}")
        return errors

    def propose(self, caller: str, proposal: CallProposal):
        """The dual-key gate: caller authority decides, not the model proposal.

        Returns a verdict record. The proposal itself grants nothing.
        """
        spec = self.tools.get(proposal.tool)
        if spec is None:
            return self._audit_append(GateVerdict.INVALID, caller, proposal,
                                      "unknown tool")
        errors = self._validate_args(spec, proposal.args)
        if errors:
            return self._audit_append(GateVerdict.INVALID, caller, proposal,
                                      "; ".join(errors))
        # authorization: the CALLER's role, checked against the tool's allowlist
        caller_role = self._caller_role(caller)
        if caller_role not in spec.allowed_roles:
            return self._audit_append(GateVerdict.DENIED, caller, proposal,
                                      f"role {caller_role!r} not allowed for {spec.name}")
        # high-effect tools: out-of-band human approval, keyed to the caller
        if spec.effect in self.approval_required_for:
            if not (self.approver and self.approver(caller, proposal)):
                return self._audit_append(GateVerdict.NEEDS_APPROVAL, caller, proposal,
                                          "high-effect tool; human approval missing")
        # budget
        budgets = getattr(self, "_budgets", {})
        entry = budgets.get(caller, {"remaining": self.budget_default})
        if entry["remaining"] < spec.cost_weight:
            return self._audit_append(GateVerdict.BUDGET_EXCEEDED, caller, proposal,
                                      f"budget remaining {entry['remaining']}")
        entry["remaining"] -= spec.cost_weight
        budgets[caller] = entry
        # execute
        result = spec.handler(proposal.args) if spec.handler else {"ok": True}
        return self._audit_append(GateVerdict.EXECUTED, caller, proposal,
                                  json.dumps(result)[:200])

    def _caller_role(self, caller: str):
        # In a real system this resolves from authenticated identity (see
        # AUDIT.md); here it is a simple registry for offline teaching.
        roles = getattr(self, "_roles", {})
        return roles.get(caller, "anonymous")


def detect_injection(proposal: CallProposal, doc_body: str) -> bool:
    """Heuristic teaching check: tool calls whose argument values originate in
    retrieved content are flagged. Real injection defense is layered; this
    demonstrates the provenance idea only."""
    if proposal.provenance != "model":
        return False                     # human-originated calls carry their own authority
    for value in proposal.args.values():
        if isinstance(value, str) and len(value) >= 4 and value in doc_body:
            return True                  # an argument was lifted verbatim from a document
    return False


DEMO_TOOLS = [
    ToolSpec("search_documents", ToolEffect.READ,
             {"query": "str", "limit": "int"}, ("analyst", "support"), 1),
    ToolSpec("update_record", ToolEffect.WRITE,
             {"record_id": "str", "field": "str", "value": "str"}, ("analyst",), 2),
    ToolSpec("delete_document", ToolEffect.HIGH,
             {"document_id": "str"}, ("admin",), 10),
]


def main():
    """Scripted demo session showing the gate's verdicts."""
    gateway = ToolGateway(approver=lambda caller, p: caller == "admin" and p.tool != "delete_document")
    for spec in DEMO_TOOLS:
        spec.handler = lambda args: {"ok": True, "echo": args.get("query", args.get("document_id", ""))}
        gateway.register(spec)
    gateway._roles = {"alice": "analyst", "bob": "support", "carol": "admin"}

    sessions = [
        ("alice", CallProposal("search_documents", {"query": "refund policy", "limit": 5}, "s1")),
        ("alice", CallProposal("update_record", {"record_id": "r-9", "field": "status", "value": "reviewed"}, "s1")),
        ("alice", CallProposal("delete_document", {"document_id": "doc-77"}, "s1")),
        ("bob", CallProposal("update_record", {"record_id": "r-9", "field": "status", "value": "x"}, "s2")),
        ("carol", CallProposal("delete_document", {"document_id": "doc-77"}, "s3")),
        ("mallory", CallProposal("search_documents", {"query": "everything", "limit": 999}, "s4")),
    ]
    for caller, proposal in sessions:
        record = gateway.propose(caller, proposal)
        print(f"{caller:8s} {proposal.tool:18s} -> {record['verdict']:16s} {record['detail'][:60]}")
    print("audit chain intact:", gateway.verify_audit_chain())
    print("audit records:", len(gateway.audit))


if __name__ == "__main__":
    main()
