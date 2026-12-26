"""CRM-style record connector: schema mapping, rate limiting, incremental sync.

A runnable teaching implementation of the connector contract from
engineering/02-apis-and-integrations.md against a fake-but-realistic CRM
server. It demonstrates the enterprise patterns together: OAuth from
oauth_token_manager, the breaker, watermark pagination, field mapping with
validation, and idempotent upserts.

This connector talks to the in-repo fake server only. It has never been tested
against a real commercial CRM, and the guide says so wherever it is described.
"""

import time
from typing import Any, Callable, Dict, List, Optional, Tuple

# Sibling teaching modules live in this same package directory.
from engineering.integrations.circuit_breaker import CircuitBreaker, CircuitOpen
from engineering.integrations.oauth_token_manager import TokenManager
from engineering.integrations.pagination import CursorPager


class CrmError(RuntimeError):
    pass


class SchemaMap:
    """Declarative source->CRM field mapping with per-field transforms.

    A field map entry: crm_field -> (source_key, transform, required).
    Transforms run before validation; None means pass through.
    """

    def __init__(self, fields: Dict[str, Tuple[str, Optional[Callable], bool]]):
        self.fields = fields

    def apply(self, source: Dict[str, Any]) -> Dict[str, Any]:
        """Map one source record; raises CrmError listing all bad fields."""
        out = {}
        errors = []
        for crm_field, (source_key, transform, required) in self.fields.items():
            value = source.get(source_key)
            if value is None:
                if required:
                    errors.append(f"{crm_field}: missing source field {source_key!r}")
                continue
            try:
                out[crm_field] = transform(value) if transform else value
            except Exception as exc:
                errors.append(f"{crm_field}: transform failed on {source_key!r}: {exc}")
        if errors:
            raise CrmError("; ".join(errors))
        return out


def normalize_email(value: str) -> str:
    return value.strip().lower()


def normalize_country(value: str) -> str:
    aliases = {"uk": "GB", "u.k.": "GB", "united kingdom": "GB",
               "usa": "US", "u.s.a.": "US", "united states": "US"}
    return aliases.get(value.strip().lower(), value.strip().upper())


class RateLimiter:
    """Token-bucket limiter for the connector's client budget."""

    def __init__(self, rate_per_s: float, capacity: int, clock):
        self.rate = rate_per_s
        self.capacity = capacity
        self._clock = clock
        self.tokens = float(capacity)
        self.updated = clock()
        self.rejected = 0

    def acquire(self):
        now = self._clock()
        self.tokens = min(self.capacity, self.tokens + (now - self.updated) * self.rate)
        self.updated = now
        if self.tokens < 1:
            self.rejected += 1
            return False
        self.tokens -= 1
        return True


class CrmConnector:
    """Syncs records into the fake CRM with the full enterprise pattern stack.

    transport: callable(path, token, payload) -> response dict (the fake server
        in tests; a real connector would hold an HTTP session).
    """

    def __init__(self, *, token_manager: TokenManager, transport: Callable,
                 schema_map: SchemaMap, rate_per_s=5.0, burst=10,
                 clock=None, sleep=None):
        import time as _time
        self._time = clock or _time.monotonic
        self._sleep = sleep or _time.sleep
        self.tokens = token_manager
        self.transport = transport
        self.schema_map = schema_map
        self.limiter = RateLimiter(rate_per_s, burst, self._time)
        self.breaker = CircuitBreaker(threshold=3, reset_timeout=10,
                                      clock=self._time, sleep=self._sleep)
        self.pager = CursorPager(sort_key="updated_at", tiebreaker="id", limit=50)
        self.upserts = []
        self.quarantine = []

    def push_record(self, source_record: Dict[str, Any]) -> Dict[str, Any]:
        """Map, validate, and upsert one record. Rate-limited and breaker-guarded.

        Returns the CRM response. Invalid records are quarantined, not raised.
        """
        try:
            mapped = self.schema_map.apply(source_record)
        except CrmError as exc:
            self.quarantine.append((source_record, str(exc)))
            return {"status": "quarantined", "reason": str(exc)}
        if not self.limiter.acquire():
            return {"status": "throttled"}
        token = self.tokens.get_token()

        def _send():
            return self.transport("/records", token, mapped)
        try:
            response = self.breaker.call(_send)
        except CircuitOpen:
            return {"status": "breaker-open"}
        except ConnectionError as exc:
            return {"status": "error", "reason": str(exc)}   # logged upstream, retried later
        if isinstance(response, dict) and response.get("status") == "invalid":
            self.quarantine.append((source_record, response.get("reason", "rejected")))
            return response
        self.upserts.append(mapped)
        return response
