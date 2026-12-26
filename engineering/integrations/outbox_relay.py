"""Transactional outbox relay demonstrating the lost-event failure class.

The pattern from system-design/06-event-driven-systems.md: business writes and
the events describing them commit in one database transaction (the outbox
table); a relay publishes and marks rows done. Without the outbox, a successful
commit plus a failed publish silently loses the event forever.

Offline teaching implementation: the database and broker are in-process fakes
with failure injection. Not a production relay.
"""

import time
from typing import Callable, Dict, List, Optional, Tuple


class OutboxDB:
    """Fake database with one transaction scope and an outbox table."""

    def __init__(self, fail_on=None):
        self.outbox: List[Dict] = []
        self.committed_business_rows: List[Dict] = []
        self._in_txn = False
        self._txn_outbox: List[Dict] = []
        self.fail_on = fail_on or set()   # topics that fail when published

    # -- transaction API ---------------------------------------------------
    def begin(self):
        self._in_txn = True
        self._txn_outbox = []

    def write_business_row(self, row):
        if not self._in_txn:
            raise RuntimeError("write outside transaction")
        self.committed_business_rows.append(row)

    def enqueue_event(self, topic, key, payload):
        if not self._in_txn:
            raise RuntimeError("event outside transaction")
        self._txn_outbox.append({"topic": topic, "key": key, "payload": payload,
                                 "published": False, "attempts": 0})

    def commit(self):
        if not self._in_txn:
            raise RuntimeError("commit outside transaction")
        self.outbox.extend(self._txn_outbox)
        self._in_txn = False

    def rollback(self):
        self._in_txn = False
        self.committed_business_rows = self.committed_business_rows[:-len(self._txn_outbox)] if self._txn_outbox else self.committed_business_rows

    # -- relay-facing API ----------------------------------------------------
    def pending_events(self):
        return [e for e in self.outbox if not e["published"]]

    def mark_published(self, event):
        event["published"] = True


class OutboxRelay:
    """Publishes pending outbox rows with retry and dead-lettering.

    publish: callable(topic, key, payload) that may raise.
    max_attempts: dead-letter a row after this many publish failures.
    """

    def __init__(self, db: OutboxDB, publish: Callable, *, max_attempts=3,
                 clock=time.monotonic, sleep=time.sleep):
        self.db = db
        self.publish = publish
        self.max_attempts = max_attempts
        self._clock = clock
        self._sleep = sleep
        self.dead_letters: List[Dict] = []
        self.publish_log: List[Tuple[str, str]] = []

    def drain_once(self):
        """One pass over pending events; returns counts."""
        published = dead = 0
        for event in self.db.pending_events():
            event["attempts"] += 1
            try:
                self.publish(event["topic"], event["key"], event["payload"])
                self.db.mark_published(event)
                self.publish_log.append((event["topic"], event["key"]))
                published += 1
            except Exception:
                if event["attempts"] >= self.max_attempts:
                    self.dead_letters.append(event)
                    event["published"] = True   # stop retrying; it is dead-lettered
                    dead += 1
                else:
                    self._sleep(0.01)
        return {"published": published, "dead_lettered": dead,
                "pending": len(self.db.pending_events())}


def record_order_with_outbox(db: OutboxDB, order):
    """The correct pattern: business row + event in one transaction."""
    db.begin()
    db.write_business_row({"type": "order", "id": order["id"]})
    db.enqueue_event("order.created", order["id"], order)
    db.commit()
