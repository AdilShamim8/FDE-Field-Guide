"""Append-only, hash-chained audit trail for the Meridian assistant.

Implements the audit-record design from system-design exercise 02: every
decision the assistant makes (answer, decline, review, tool gate) is written as
an immutable record chaining the previous record's hash. Tampering with any
record breaks the chain and is detected by verify(). Redaction runs at write
time: configured sensitive keys never reach the log.

Teaching implementation: process-local storage. A production audit trail is
durable and insert-only at the database level (see AUDIT.md).
"""

import hashlib
import json
import time
from typing import Any, Dict, List, Optional

REDACTED_KEYS = {"customer_id", "shipment_id", "declared_value", "email"}


def redact(args: Dict[str, Any]) -> Dict[str, Any]:
    """Mask configured sensitive keys at write time."""
    out = {}
    for key, value in args.items():
        out[key] = "[redacted]" if key in REDACTED_KEYS and value is not None else value
    return out


class AuditLog:
    def __init__(self, *, clock=time.time):
        self.records: List[Dict[str, Any]] = []
        self._prev = "GENESIS"
        self._clock = clock

    def append(self, action: str, caller: str, detail: Optional[Dict] = None) -> Dict[str, Any]:
        record = {
            "ts": round(self._clock(), 3),
            "action": action,
            "caller": caller,
            "detail": redact(detail or {}),
            "prev": self._prev,
        }
        record["hash"] = self._hash(record)
        self.records.append(record)
        self._prev = record["hash"]
        return record

    @staticmethod
    def _hash(record: Dict[str, Any]) -> str:
        payload = {k: v for k, v in record.items() if k != "hash"}
        return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()

    def verify(self) -> bool:
        prev = "GENESIS"
        for r in self.records:
            if r["prev"] != prev:
                return False
            expected = {k: v for k, v in r.items() if k not in ("hash", "prev")}
            expected["prev"] = prev
            if r["hash"] != self._hash(expected):
                return False
            prev = r["hash"]
        return True

    def tail(self, n: int = 10) -> List[Dict[str, Any]]:
        return self.records[-n:]
