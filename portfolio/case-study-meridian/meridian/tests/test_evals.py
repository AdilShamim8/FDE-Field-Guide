"""Tests: the golden set passes and the harness detects planted failures."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from meridian.assistant import MeridianAssistant
from meridian.evals import GOLDEN, run_evals


def test_golden_set_shape():
    ids = [c["id"] for c in GOLDEN]
    assert len(ids) == len(set(ids))
    assert any(c["verdict"] == "decline" for c in GOLDEN)


def test_all_golden_cases_pass():
    report = run_evals()
    assert report["passed"] == report["total"], report["failed"]
    assert report["failed"] == []


def test_harness_detects_a_permission_regression():
    """If agents could suddenly see restricted docs, the harness must fail."""
    assistant = MeridianAssistant()
    assistant.resolver.set_role("eval-agent", "supervisor")   # planted regression:
    assistant.resolver.set_role("eval-supervisor", "supervisor")
    report = run_evals(assistant)
    assert report["failed"], "planted permission regression was not detected"
    failed_ids = {f["id"] for f in report["failed"]}
    assert "restricted-claims-agent" in failed_ids


def test_harness_detects_a_grounding_regression():
    """If the assistant answered with no evidence, the harness must fail."""
    class LooseAssistant(MeridianAssistant):
        def ask(self, caller, query):
            answer = super().ask(caller, query)
            if answer.verdict == "decline" and query.strip():
                from meridian.assistant import Answer, VERDICT_ANSWER
                return Answer(VERDICT_ANSWER, "guessed text", ["POL-001 fake.section"])
            return answer
    assistant = LooseAssistant()
    assistant.resolver.set_role("eval-agent", "agent")
    assistant.resolver.set_role("eval-supervisor", "supervisor")
    report = run_evals(assistant)
    assert report["failed"]
