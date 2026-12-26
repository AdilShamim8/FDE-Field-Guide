"""Interactive mock round runner: scenario, prompt, rubric, score.

Deterministic, offline, stdlib only. A scenario presents its prompt, accepts
free-text or option answers per question, and scores against the rubric with
written feedback. --reveal shows the expected reasoning after scoring; the
point is the comparison, not the score alone.

Teaching material: scenarios are authored practice cases, not records of any
company's interview.
"""

import argparse
import json
from pathlib import Path
from typing import Dict, List

SCENARIO_DIR = Path(__file__).resolve().parent / "scenarios"


class RoundScore:
    def __init__(self, scenario_id: str):
        self.scenario_id = scenario_id
        self.points = 0.0
        self.max_points = 0.0
        self.feedbacks: List[str] = []

    def grade(self, criterion: Dict, answer_text: str) -> bool:
        """Grade one criterion: keywords are a floor, not a ceiling - the
        learner should exceed them. A hit scores the criterion's points."""
        self.max_points += criterion["points"]
        keywords = [k.lower() for k in criterion["keywords"]]
        text = answer_text.lower()
        hit = any(k in text for k in keywords)
        if hit:
            self.points += criterion["points"]
            self.feedbacks.append(f"met: {criterion['name']}")
        else:
            self.feedbacks.append(f"not evidenced: {criterion['name']} "
                                  f"(look for: {', '.join(criterion['keywords'][:3])})")
        return hit

    def summary(self) -> str:
        pct = (self.points / self.max_points * 100) if self.max_points else 0
        band = ("strong" if pct >= 80 else
                "developing" if pct >= 50 else "repeat the drill")
        lines = [f"scenario: {self.scenario_id}",
                 f"score: {self.points:g}/{self.max_points:g} ({pct:.0f}%) - {band}"]
        for fb in self.feedbacks:
            lines.append(f"  - {fb}")
        lines.append("Keywords are a floor, not a ceiling: compare your reasoning "
                     "with --reveal, then re-attempt cold.")
        return "\n".join(lines)


def load_scenario(scenario_id: str) -> Dict:
    path = SCENARIO_DIR / f"{scenario_id}.json"
    if not path.exists():
        available = sorted(p.stem for p in SCENARIO_DIR.glob("*.json"))
        raise SystemExit(f"unknown scenario {scenario_id!r}; available: {available}")
    return json.loads(path.read_text(encoding="utf-8"))


def run_round(scenario: Dict, answers: Dict[str, str]) -> RoundScore:
    score = RoundScore(scenario["id"])
    for step in scenario["steps"]:
        answer_text = answers.get(step["id"], "")
        for criterion in step["criteria"]:
            score.grade(criterion, answer_text)
    return score


def interactive(scenario: Dict) -> RoundScore:
    answers = {}
    print(f"=== {scenario['title']} ===")
    print(scenario["prompt"] + "\n")
    for step in scenario["steps"]:
        print(f"--- {step['id']}: {step['question']}")
        if step.get("options"):
            for opt in step["options"]:
                print(f"   - {opt}")
        answers[step["id"]] = input("your answer: ")
        print()
    return run_round(scenario, answers)


def main():
    parser = argparse.ArgumentParser(description="Mock interview round runner")
    parser.add_argument("--scenario", help="scenario id to run")
    parser.add_argument("--list", action="store_true", help="list scenarios")
    parser.add_argument("--reveal", action="store_true",
                        help="print expected reasoning after scoring")
    args = parser.parse_args()

    if args.list or not args.scenario:
        for p in sorted(SCENARIO_DIR.glob("*.json")):
            data = json.loads(p.read_text(encoding="utf-8"))
            print(f"{data['id']:24s} {data['title']}")
        return

    scenario = load_scenario(args.scenario)
    score = interactive(scenario)
    print(score.summary())
    if args.reveal:
        print("\nexpected reasoning:")
        for step in scenario["steps"]:
            print(f"  {step['id']}: {step['expected']}")


if __name__ == "__main__":
    main()
