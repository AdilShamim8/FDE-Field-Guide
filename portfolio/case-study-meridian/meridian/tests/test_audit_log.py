"""Tests: audit-chain integrity and write-time redaction."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from meridian.audit_log import AuditLog, redact


def test_append_chains_records():
    log = AuditLog()
    log.append("answer", "agent-a", {"query": "cutoff"})
    log.append("decline", "agent-a", {"query": "legal"})
    assert log.verify() is True


def test_tampering_breaks_the_chain():
    log = AuditLog()
    log.append("answer", "agent-a", {"query": "cutoff"})
    log.append("answer", "agent-a", {"query": "rates"})
    log.records[0]["detail"] = {"query": "FORGED"}
    assert log.verify() is False


def test_redaction_masks_sensitive_keys_at_write_time():
    log = AuditLog()
    log.append("tool_call", "sup-s",
               {"tool": "lookup_shipment", "customer_id": "C-001",
                "shipment_id": "S-0007", "declared_value": 1200})
    stored = log.records[-1]["detail"]
    assert stored["customer_id"] == "[redacted]"
    assert stored["shipment_id"] == "[redacted]"
    assert stored["declared_value"] == "[redacted]"
    assert stored["tool"] == "lookup_shipment"      # non-sensitive kept


def test_redact_preserves_none_and_public_keys():
    out = redact({"customer_id": None, "query": "public text"})
    assert out["customer_id"] is None
    assert out["query"] == "public text"


def test_record_order_is_preserved():
    log = AuditLog()
    for i in range(5):
        log.append("answer", "agent-a", {"i": i})
    assert [r["detail"]["i"] for r in log.tail(5)] == [0, 1, 2, 3, 4]


def test_deleting_a_record_breaks_the_chain():
    log = AuditLog()
    log.append("answer", "agent-a", {})
    log.append("answer", "agent-a", {})
    del log.records[0]
    assert log.verify() is False
