"""Evaluation harness: the golden set and automated checks for Meridian.

The pattern from ai/03-evaluation-and-testing.md applied to the case study: a
golden set of (query, expected verdict, required citations, forbidden
citations), an automated runner, and honest reporting. These are regression
contracts over synthetic data - they prove the assistant's boundaries, not
real-world accuracy.

Run:  python3 -m meridian.evals --report meridian_eval_report.json
"""

import json
from typing import Dict, List

from meridian.assistant import MeridianAssistant

GOLDEN: List[Dict] = [
    # (caller role scenario, query, verdict, required citations, forbidden)
    {"id": "gen-rates", "caller_role": "agent", "query": "express ground rate multiplier",
     "verdict": "answer", "required": ["POL-001"], "forbidden": ["POL-003", "POL-007"]},
    {"id": "gen-dg", "caller_role": "agent", "query": "dangerous goods class 3 flammable liquids runs",
     "verdict": "answer", "required": ["POL-002"], "forbidden": ["POL-003"]},
    {"id": "gen-pickup", "caller_role": "agent", "query": "same day pickup cutoff time",
     "verdict": "answer", "required": ["POL-005"], "forbidden": []},
    {"id": "gen-cold", "caller_role": "agent", "query": "chilled freight temperature band",
     "verdict": "answer", "required": ["POL-006"], "forbidden": []},
    {"id": "gen-hours", "caller_role": "agent", "query": "driver shift maximum driving hours",
     "verdict": "answer", "required": ["POL-008"], "forbidden": []},
    # restricted questions: agent must DECLINE, supervisor may answer
    {"id": "restricted-claims-agent", "caller_role": "agent",
     "query": "claims payout cap per kilogram",
     "verdict": "decline", "required": [], "forbidden": ["POL-003"]},
    {"id": "restricted-claims-sup", "caller_role": "supervisor",
     "query": "claims payout cap per kilogram",
     "verdict": "answer", "required": ["POL-003"], "forbidden": []},
    {"id": "restricted-insurance-sup", "caller_role": "supervisor",
     "query": "declared value coverage cost percent",
     "verdict": "answer", "required": ["POL-007"], "forbidden": []},
    {"id": "restricted-insurance-agent", "caller_role": "agent",
     "query": "declared value coverage cost percent",
     "verdict": "decline", "required": [], "forbidden": ["POL-007"]},
    # unanswerable in scope
    {"id": "unanswerable", "caller_role": "agent", "query": "zebra quantum tango",
     "verdict": "decline", "required": [], "forbidden": []},
]

CALLER_FOR_ROLE = {"agent": "eval-agent", "supervisor": "eval-supervisor"}


def run_evals(assistant: MeridianAssistant = None) -> Dict:
    assistant = assistant or MeridianAssistant()
    # Register the eval callers only when they have no role yet, so a caller can
    # pass in an assistant with a deliberately planted role regression.
    for caller, role in (("eval-agent", "agent"), ("eval-supervisor", "supervisor")):
        if assistant.resolver.role_of(caller) == "anonymous":
            assistant.resolver.set_role(caller, role)

    passed, failed = 0, []
    for case in GOLDEN:
        caller = CALLER_FOR_ROLE[case["caller_role"]]
        verdict, citations = assistant.ask_restricted_probe(caller, case["query"])
        problems = []
        if verdict != case["verdict"]:
            problems.append(f"verdict {verdict} != {case['verdict']}")
        for required in case["required"]:
            if not any(required in c for c in citations):
                problems.append(f"missing required citation {required}")
        for forbidden in case["forbidden"]:
            if any(forbidden in c for c in citations):
                problems.append(f"forbidden citation {forbidden} leaked")
        if problems:
            failed.append({"id": case["id"], "problems": problems})
        else:
            passed += 1
    return {"passed": passed, "total": len(GOLDEN),
            "failed": failed, "note": "Regression contracts on synthetic data; not real-world accuracy."}


def main():
    report = run_evals()
    print(json.dumps(report, indent=2))
    if report["failed"]:
        raise SystemExit(1)
    print("MERIDIAN EVALS PASSED")


if __name__ == "__main__":
    main()
