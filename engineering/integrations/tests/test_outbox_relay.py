"""Tests for the outbox relay: atomicity, retry, dead letters."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engineering.integrations.outbox_relay import (
    OutboxDB, OutboxRelay, record_order_with_outbox)


def make_broker(fail_topics=(), times=1):
    state = {"received": [], "failures": {}}

    def publish(topic, key, payload):
        if topic in fail_topics:
            count = state["failures"].get(topic, 0) + 1
            state["failures"][topic] = count
            if count <= times:
                raise ConnectionError(f"broker down for {topic}")
        state["received"].append((topic, key))
    return state, publish


def test_commit_makes_event_visible_atomically():
    db = OutboxDB()
    record_order_with_outbox(db, {"id": "o1", "total": 10})
    pending = db.pending_events()
    assert len(pending) == 1 and pending[0]["topic"] == "order.created"


def test_rollback_leaves_no_event_and_no_row():
    db = OutboxDB()
    db.begin()
    db.write_business_row({"type": "order", "id": "o1"})
    db.enqueue_event("order.created", "o1", {"id": "o1"})
    db.rollback()
    assert db.pending_events() == []
    assert db.committed_business_rows == []


def test_relay_publishes_and_marks_done():
    db = OutboxDB()
    record_order_with_outbox(db, {"id": "o1"})
    record_order_with_outbox(db, {"id": "o2"})
    state, publish = make_broker()
    relay = OutboxRelay(db, publish)
    counts = relay.drain_once()
    assert counts == {"published": 2, "dead_lettered": 0, "pending": 0}
    assert len(state["received"]) == 2


def test_retry_recovers_transient_broker_failure():
    db = OutboxDB()
    record_order_with_outbox(db, {"id": "o1"})
    state, publish = make_broker(fail_topics=("order.created",), times=1)
    relay = OutboxRelay(db, publish, max_attempts=3)
    first = relay.drain_once()
    assert first["pending"] == 1
    second = relay.drain_once()
    assert second["published"] == 1
    assert ("order.created", "o1") in state["received"]


def test_persistent_failure_dead_letters_after_max_attempts():
    db = OutboxDB()
    record_order_with_outbox(db, {"id": "o1"})
    state, publish = make_broker(fail_topics=("order.created",), times=99)
    relay = OutboxRelay(db, publish, max_attempts=2)
    relay.drain_once()
    relay.drain_once()
    assert len(relay.dead_letters) == 1
    assert relay.db.pending_events() == []     # not retried forever


def test_one_bad_event_does_not_block_the_rest():
    db = OutboxDB()
    record_order_with_outbox(db, {"id": "good"})
    record_order_with_outbox(db, {"id": "bad"})
    # make only the bad event's topic fail: distinct topics per key
    def publish(topic, key, payload):
        if key == "bad":
            raise ConnectionError("bad topic down")
        state["received"].append((topic, key))
    state = {"received": []}
    relay = OutboxRelay(db, publish, max_attempts=1)
    counts = relay.drain_once()
    assert counts["published"] == 1 and counts["dead_lettered"] == 1
    assert [k for _, k in state["received"]] == ["good"]
