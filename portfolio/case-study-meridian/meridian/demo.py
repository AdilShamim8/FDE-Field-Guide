"""Scripted demo session for the Meridian assistant (synthetic case study).

Run from portfolio/case-study-meridian:  python3 -m meridian.demo
"""

from meridian.assistant import MeridianAssistant
from meridian.synthetic_data import build_corpus


def main():
    assistant = MeridianAssistant(corpus=build_corpus())
    assistant.resolver.set_role("agent-a", "agent")
    assistant.resolver.set_role("sup-s", "supervisor")

    session = [
        ("agent-a", "What is the express ground rate multiplier?"),
        ("agent-a", "What is the claims payout cap per kilogram?"),
        ("sup-s", "What is the claims payout cap per kilogram?"),
        ("stranger", "What is the standard rate minimum?"),
        ("agent-a", "TOOL: cancel_shipment S-0007"),
    ]
    print("Meridian assistant demo (synthetic corpus, strict grounding)\n")
    for caller, utterance in session:
        if utterance.startswith("TOOL: "):
            tool, _, arg = utterance[len("TOOL: "):].partition(" ")
            verdict = assistant.propose_tool(caller, tool, {"shipment_id": arg})
            print(f"[{caller}] proposes {tool}({arg})  ->  {verdict}\n")
            continue
        answer = assistant.ask(caller, utterance)
        print(f"[{caller}] {utterance}")
        print(f"  verdict: {answer.verdict}")
        if answer.citations:
            print(f"  citations: {', '.join(answer.citations)}")
        print(f"  answer: {answer.text[:140]}...\n")

    print("audit trail (last 6):")
    for record in assistant.audit.tail(6):
        print(f"  {record['action']:18s} {record['caller']:9s} hash={record['hash'][:12]}")
    print("chain verifies:", assistant.audit.verify())
    print("metrics:", assistant.metrics())
    print("\nScenario note: Meridian is synthetic; every datum is authored teaching material.")


if __name__ == "__main__":
    main()
