"""Tests: scenario integrity, grading mechanics, honest feedback."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from interviews.simulators.mock_round import load_scenario, run_round


def test_scenarios_load_and_have_required_fields():
    for name in ("build-vs-buy", "business-impact", "discovery-ladder"):
        scenario = load_scenario(name)
        assert scenario["id"] == name
        assert scenario["prompt"]
        assert scenario["steps"]
        for step in scenario["steps"]:
            assert step["question"] and step["criteria"]
            assert step.get("expected"), f"{name}/{step['id']} needs expected reasoning"
            total = sum(c["points"] for c in step["criteria"])
            assert total > 0


def test_scenario_files_are_valid_json_on_disk():
    directory = Path(__file__).resolve().parents[1] / "scenarios"
    files = list(directory.glob("*.json"))
    assert len(files) >= 3
    for f in files:
        json.loads(f.read_text(encoding="utf-8"))     # raises on malformed


def test_strong_answer_scores_high():
    scenario = load_scenario("build-vs-buy")
    answers = {
        "constraints": "First I pull the ticket data baseline - volume per day - and confirm who operates it and whether compliance lets ticket text leave.",
        "options": "Three options: buy at 40 seats x 12 per month; build covering 70 percent with a review path for the rest; or do nothing and keep the current cost.",
        "recommendation": "Run a two-week pilot with a measured comparison and an eval set; revisit the buy if volume grows 10x.",
    }
    score = run_round(scenario, answers)
    assert score.points >= 10
    assert any("met:" in fb for fb in score.feedbacks)


def test_empty_answer_scores_zero_with_feedback():
    scenario = load_scenario("business-impact")
    score = run_round(scenario, {"baseline": "", "metrics": "", "uncertainty": ""})
    assert score.points == 0
    assert score.max_points > 0
    assert all("not evidenced" in fb for fb in score.feedbacks)


def test_partial_answer_scores_partial_credit():
    scenario = load_scenario("discovery-ladder")
    score = run_round(scenario, {
        "walkthrough": "Walk me through the last time end to end.",
        "evidence": "no idea",
        "outcome": "What would change if this were gone?",
        "decider": "",
    })
    assert 0 < score.points < score.max_points
    met = [fb for fb in score.feedbacks if fb.startswith("met:")]
    missed = [fb for fb in score.feedbacks if fb.startswith("not evidenced:")]
    assert met and missed
