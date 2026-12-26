"""Tests for the idempotent sync engine: dedupe, retries, dead letters."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engineering.integrations.idempotent_sync import (
    ConflictPolicy, SyncEngine, SyncRecord)


class FakeRemote:
    """Queue-based remote with replay support (at-least-once semantics)."""

    def __init__(self, batches):
        self.batches = [list(b) for b in batches]
        self.fetch_log = []

    def fetch_changes(self, watermark):
        self.fetch_log.append(watermark)
        if not self.batches:
            return [], (watermark or 0)
        batch = self.batches.pop(0)
        return batch, (watermark or 0) + 1


class FlakyRemote(FakeRemote):
    """Fails the store on specific records a few times before succeeding."""

    def __init__(self, batches, fail_on, times):
        super().__init__(batches)
        self.fail_on = fail_on
        self.times = times


class FakeStore:
    def __init__(self, fail_on=None):
        self.rows = {}
        self.writes = 0
        self.fail_on = fail_on or {}

    def get_revision(self, key):
        return self.rows.get(key, (None, None))[1]

    def upsert(self, record):
        remaining = self.fail_on.get(record.key, 0)
        if remaining > 0:
            self.fail_on[record.key] = remaining - 1
            raise ConnectionError(f"store hiccup on {record.key}")
        self.rows[record.key] = (record.payload, record.revision)
        self.writes += 1


def rec(key, rev, tag="v"):
    return SyncRecord(key, rev, {"tag": f"{tag}{rev}"})


def test_applies_each_record_once():
    remote = FakeRemote([[rec("a", 1), rec("b", 1)], []])
    store = FakeStore()
    engine = SyncEngine(remote, store)
    result = engine.run_to_exhaustion()
    assert result.applied == ["a", "b"]
    assert store.writes == 2


def test_replayed_batch_is_skipped_not_reapplied():
    remote = FakeRemote([[rec("a", 1)], [rec("a", 1)], []])  # at-least-once redelivery
    store = FakeStore()
    engine = SyncEngine(remote, store)
    engine.run_once()
    result = engine.run_once()
    assert result.skipped_duplicates == ["a"]
    assert store.writes == 1


def test_watermark_advances_and_prevents_refetch():
    remote = FakeRemote([[rec("a", 1)], []])
    store = FakeStore()
    engine = SyncEngine(remote, store)
    engine.run_to_exhaustion()
    assert engine.watermark == 2
    engine.run_once()                                    # the next cycle starts after
    assert remote.fetch_log[-1] == 2


def test_retry_recovers_transient_store_failure():
    remote = FakeRemote([[rec("a", 1)], []])
    store = FakeStore(fail_on={"a": 2})                  # fails twice, then works
    engine = SyncEngine(remote, store, max_retries=3)
    result = engine.run_once()
    assert result.applied == ["a"]
    assert store.writes == 1


def test_persistent_failure_dead_letters_and_continues():
    remote = FakeRemote([[rec("a", 1), rec("b", 1)], []])
    store = FakeStore(fail_on={"a": 99})
    engine = SyncEngine(remote, store, max_retries=2)
    result = engine.run_once()
    assert result.dead_letters and result.dead_letters[0][0] == "a"
    assert result.applied == ["b"]                      # one bad record does not block


def test_out_of_order_revision_does_not_downgrade():
    remote = FakeRemote([[rec("a", 3)], [rec("a", 2)], []])  # late, lower revision
    store = FakeStore()
    engine = SyncEngine(remote, store)
    engine.run_once()
    result = engine.run_once()
    assert result.skipped_duplicates == ["a"]
    assert store.get_revision("a") == 3                 # no downgrade


def test_quarantine_policy_flags_nonlinear_revisions():
    remote = FakeRemote([[rec("a", 5)], []])
    store = FakeStore()
    store.rows = {"a": ({"tag": "v2"}, 2)}              # gap: 2 -> 5
    engine = SyncEngine(remote, store, conflict_policy=ConflictPolicy.QUARANTINE)
    result = engine.run_once()
    assert result.dead_letters and "non-linear" in result.dead_letters[0][1]


def test_last_write_wins_allows_revision_jumps():
    remote = FakeRemote([[rec("a", 9)], []])
    store = FakeStore()
    store.rows = {"a": ({"tag": "v2"}, 2)}
    engine = SyncEngine(remote, store, conflict_policy=ConflictPolicy.LAST_WRITE_WINS)
    result = engine.run_once()
    assert result.applied == ["a"]
    assert store.get_revision("a") == 9
