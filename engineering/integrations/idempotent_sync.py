"""Idempotent record synchronization engine.

Ties the enterprise sync patterns together: watermark-based incremental fetch,
idempotency keys, conflict policy, a durable sync ledger, and retry with
dead-lettering. The store and remote are injected; tests run offline.

Teaching implementation for engineering/03-data-pipelines.md and the
integrations module. Not a production connector.
"""

import time
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Callable, Dict, List, Optional, Tuple


class ConflictPolicy(Enum):
    LAST_WRITE_WINS = "last_write_wins"
    SOURCE_WINS = "source_wins"
    QUARANTINE = "quarantine"


@dataclass
class SyncRecord:
    key: str
    revision: int
    payload: Dict[str, Any]


@dataclass
class SyncResult:
    applied: List[str] = field(default_factory=list)
    skipped_duplicates: List[str] = field(default_factory=list)
    quarantined: List[str] = field(default_factory=list)
    dead_letters: List[Tuple[str, str]] = field(default_factory=list)


class SyncEngine:
    """Pull records from `remote.fetch_changes(watermark)` and apply them to
    `store.upsert(record)` exactly once per (key, revision).

    ledger: append-only dict of key -> last applied revision.
    watermark: returned by the remote after each fetch (monotonic).
    """

    def __init__(self, remote, store, *, conflict_policy=ConflictPolicy.SOURCE_WINS,
                 max_retries=3, clock=time.monotonic, sleep=time.sleep):
        self.remote = remote
        self.store = store
        self.conflict_policy = conflict_policy
        self.max_retries = max_retries
        self._clock = clock
        self._sleep = sleep
        self.ledger: Dict[str, int] = {}
        self.watermark = None

    def _already_applied(self, record):
        return record.key in self.ledger and self.ledger[record.key] >= record.revision

    def _apply_once(self, record) -> bool:
        """Apply one record honoring idempotency; returns True if applied."""
        if self._already_applied(record):
            return False
        stored_revision = self.store.get_revision(record.key)
        if stored_revision is not None and stored_revision >= record.revision:
            self.ledger[record.key] = stored_revision
            return False
        if stored_revision is not None and stored_revision != record.revision - 1 \
                and self.conflict_policy is ConflictPolicy.QUARANTINE:
            raise ValueError(f"non-linear revision for {record.key}")
        self.store.upsert(record)
        self.ledger[record.key] = record.revision
        return True

    def run_once(self) -> SyncResult:
        """Fetch one batch and apply it with retry + dead-lettering."""
        result = SyncResult()
        batch, watermark = self.remote.fetch_changes(self.watermark)
        for record in batch:
            if self._already_applied(record):
                result.skipped_duplicates.append(record.key)
                continue
            attempt = 0
            while True:
                try:
                    if self._apply_once(record):
                        result.applied.append(record.key)
                    else:
                        result.skipped_duplicates.append(record.key)
                    break
                except Exception as exc:              # remote/store hiccups
                    attempt += 1
                    if attempt > self.max_retries:
                        result.dead_letters.append((record.key, str(exc)))
                        break
                    self._sleep(2 ** attempt * 0.01)  # exponential backoff
        if watermark is not None:
            self.watermark = watermark
        return result

    def run_to_exhaustion(self, max_batches=100) -> SyncResult:
        """Apply batches until the remote reports no new changes."""
        combined = SyncResult()
        for _ in range(max_batches):
            result = self.run_once()
            combined.applied.extend(result.applied)
            combined.skipped_duplicates.extend(result.skipped_duplicates)
            combined.quarantined.extend(result.quarantined)
            combined.dead_letters.extend(result.dead_letters)
            if not result.applied and not result.skipped_duplicates:
                return combined          # remote had nothing new: exhausted
        raise RuntimeError("remote never reported exhaustion")
