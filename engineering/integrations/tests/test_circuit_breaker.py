"""Tests for the circuit breaker: open, probe, recovery, rejection."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engineering.integrations.circuit_breaker import (
    BreakerState, CircuitBreaker, CircuitOpen)


def boom(_=None):
    raise ConnectionError("dependency down")


def make(**kw):
    now = [1000.0]
    kw.setdefault("clock", lambda: now[0])
    breaker = CircuitBreaker(**kw)
    return breaker, now


def test_closed_passes_traffic_and_resets_fail_count():
    breaker, _ = make(threshold=3)
    assert breaker.call(lambda: "ok") == "ok"
    with pytest.raises(ConnectionError):
        breaker.call(boom)
    assert breaker.call(lambda: "ok") == "ok"   # one failure resets on success
    assert breaker.state is BreakerState.CLOSED


def test_opens_after_consecutive_threshold():
    breaker, _ = make(threshold=3)
    for _ in range(3):
        with pytest.raises(ConnectionError):
            breaker.call(boom)
    assert breaker.state is BreakerState.OPEN


def test_open_rejects_without_calling_dependency():
    breaker, _ = make(threshold=1)
    with pytest.raises(ConnectionError):
        breaker.call(boom)
    calls = []
    with pytest.raises(CircuitOpen):
        breaker.call(lambda: calls.append(1) or "should not run")
    assert calls == []                            # dependency never touched
    assert breaker.call_log[-1] == ("rejected", "open")


def test_half_open_probe_after_timeout():
    breaker, now = make(threshold=1, reset_timeout=30)
    with pytest.raises(ConnectionError):
        breaker.call(boom)
    now[0] += 29
    with pytest.raises(CircuitOpen):
        breaker.call(lambda: "ok")               # still open
    now[0] += 2
    assert breaker.call(lambda: "ok") == "ok"    # probe passes: half-open
    assert breaker.state is BreakerState.HALF_OPEN


def test_probe_failure_reopens_immediately():
    breaker, now = make(threshold=1, reset_timeout=30, half_open_successes=2)
    with pytest.raises(ConnectionError):
        breaker.call(boom)
    now[0] += 31
    with pytest.raises(ConnectionError):
        breaker.call(boom)                        # probe fails
    assert breaker.state is BreakerState.OPEN
    assert breaker.opened_at == now[0]


def test_two_probes_close_the_breaker():
    breaker, now = make(threshold=1, reset_timeout=30, half_open_successes=2)
    with pytest.raises(ConnectionError):
        breaker.call(boom)
    now[0] += 31
    breaker.call(lambda: "p1")
    breaker.call(lambda: "p2")
    assert breaker.state is BreakerState.CLOSED
    assert breaker.call(lambda: "normal") == "normal"


def test_rejected_calls_do_not_count_as_failures():
    breaker, now = make(threshold=1, reset_timeout=10)
    with pytest.raises(ConnectionError):
        breaker.call(boom)
    for _ in range(50):                           # a flood of rejected calls
        with pytest.raises(CircuitOpen):
            breaker.call(lambda: "x")
    assert breaker.failures == 1                  # did not grow
