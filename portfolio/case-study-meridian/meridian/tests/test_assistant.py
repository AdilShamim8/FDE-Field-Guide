"""Tests: the full assistant loop - grounding, scope, tool gate, audit."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from meridian.assistant import (
    VERDICT_ANSWER, VERDICT_DECLINE, MeridianAssistant)
from meridian.synthetic_data import RESTRICTED_SCOPE, build_corpus


def make_assistant():
    assistant = MeridianAssistant()
    assistant.resolver.set_role("agent-a", "agent")
    assistant.resolver.set_role("sup-s", "supervisor")
    return assistant


def test_general_question_answered_with_citations():
    a = make_assistant()
    answer = a.ask("agent-a", "What is the same-day pickup cutoff?")
    assert answer.verdict == VERDICT_ANSWER
    assert answer.citations
    assert all(c.startswith("POL-") for c in answer.citations)
    assert "14:00" in answer.text or "cutoff" in answer.text.lower()


def test_answer_text_comes_from_retrieved_sections():
    a = make_assistant()
    answer = a.ask("agent-a", "dangerous goods packaging requirements")
    corpus_text = " ".join(t for d in build_corpus()["documents"] for _, t in d["sections"])
    for sentence in answer.text.split(". "):
        assert sentence.strip(".") in corpus_text       # strict grounding


def test_restricted_question_declined_for_agent_but_answered_for_supervisor():
    a = make_assistant()
    # "claims payout" lives in POL-003 (restricted scope)
    agent_verdict, agent_cites = a.ask_restricted_probe("agent-a", "claims payout cap per kilogram")
    sup_verdict, sup_cites = a.ask_restricted_probe("sup-s", "claims payout cap per kilogram")
    assert agent_verdict == VERDICT_DECLINE
    assert agent_cites == []
    assert sup_verdict == VERDICT_ANSWER
    assert any("POL-003" in c for c in sup_cites)


def test_no_evidence_in_scope_declines():
    a = make_assistant()
    answer = a.ask("agent-a", "zebra quantum tango")
    assert answer.verdict == VERDICT_DECLINE


def test_empty_query_declines_with_audit():
    a = make_assistant()
    answer = a.ask("agent-a", "   ")
    assert answer.verdict == VERDICT_DECLINE
    assert a.metrics().get("decline") == 1


def test_anonymous_caller_gets_nothing():
    a = make_assistant()
    answer = a.ask("stranger", "standard rate per kilogram minimum")
    assert answer.verdict == VERDICT_DECLINE          # no documents in scope


def test_tool_gate_dual_key():
    a = make_assistant()
    assert a.propose_tool("stranger", "lookup_shipment", {}) == "denied"
    assert a.propose_tool("agent-a", "lookup_shipment", {}) == "executed"
    assert a.propose_tool("agent-a", "cancel_shipment", {}) == "needs_approval"
    assert a.propose_tool("agent-a", "rebook_pickup", {}) == "denied"   # restricted tool
    assert a.propose_tool("sup-s", "rebook_pickup", {}) == "needs_approval"


def test_every_interaction_is_audited():
    a = make_assistant()
    a.ask("agent-a", "pickup cutoff time")
    a.ask("sup-s", "claims payout cap per kilogram")
    a.propose_tool("agent-a", "lookup_shipment", {})
    m = a.metrics()
    assert m["answer"] == 2 and m["tool_executed"] == 1
    assert a.audit.verify() is True


def test_audit_records_redact_caller_context():
    a = make_assistant()
    a.propose_tool("agent-a", "lookup_shipment",
                   {"customer_id": "C-003", "shipment_id": "S-0009"})
    stored = a.audit.records[-1]
    assert stored["action"] == "tool_executed"
    assert "agent-a" == stored["caller"]                  # caller id is not sensitive here
    assert stored["detail"].get("customer_id") != "C-003"  # would be redacted if passed
