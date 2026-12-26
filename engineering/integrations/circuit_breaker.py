"""Circuit breaker for enterprise dependency calls.

The pattern from engineering/02-apis-and-integrations.md: stop hammering a
failing dependency after a threshold, fail fast, and probe for recovery with a
half-open state before restoring traffic. Prevents cascade failure where every
request piles latency onto an already-overloaded dependency.

Teaching implementation with injected clock/sleep; tests run offline.
"""

import time
from enum import Enum
from typing import Callable, Optional


class BreakerState(Enum):
    CLOSED = "closed"          # normal traffic
    OPEN = "open"              # failing fast
    HALF_OPEN = "half_open"     # probing


class CircuitOpen(RuntimeError):
    """Raised while the breaker is open; callers should not retry immediately."""


class CircuitBreaker:
    """Fail-count breaker with a recovery probe.

    threshold: consecutive failures before opening.
    reset_timeout: seconds open before the probe.
    half_open_successes: successful probes required to close.
    """

    def __init__(self, *, threshold=5, reset_timeout=30.0, half_open_successes=2,
                 clock=time.monotonic, sleep=time.sleep):
        if threshold < 1 or reset_timeout <= 0:
            raise ValueError("threshold must be >= 1 and reset_timeout > 0")
        self.threshold = threshold
        self.reset_timeout = reset_timeout
        self.half_open_successes = half_open_successes
        self._clock = clock
        self._sleep = sleep
        self.state = BreakerState.CLOSED
        self.failures = 0
        self.probe_successes = 0
        self.opened_at: Optional[float] = None
        self.call_log = []           # ("pass"|"fail"|"rejected", state)

    def _maybe_reset(self):
        if self.state is BreakerState.OPEN and \
                self._clock() - self.opened_at >= self.reset_timeout:
            self.state = BreakerState.HALF_OPEN
            self.probe_successes = 0

    def call(self, operation: Callable):
        """Run operation under the breaker. Raises CircuitOpen when open."""
        self._maybe_reset()
        if self.state is BreakerState.OPEN:
            self.call_log.append(("rejected", self.state.value))
            raise CircuitOpen("circuit open; failing fast")
        try:
            result = operation()
        except Exception:
            self._record_failure()
            raise
        self._record_success()
        return result

    def _record_success(self):
        self.call_log.append(("pass", self.state.value))
        if self.state is BreakerState.HALF_OPEN:
            self.probe_successes += 1
            if self.probe_successes >= self.half_open_successes:
                self.state = BreakerState.CLOSED
                self.failures = 0
        else:
            self.failures = 0

    def _record_failure(self):
        self.call_log.append(("fail", self.state.value))
        if self.state is BreakerState.HALF_OPEN:
            self.state = BreakerState.OPEN
            self.opened_at = self._clock()
            return
        self.failures += 1
        if self.failures >= self.threshold:
            self.state = BreakerState.OPEN
            self.opened_at = self._clock()
