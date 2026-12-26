"""Decision-based customer discovery simulation (synthetic scenario, stdlib only).

A learner plays an FDE running a first discovery call with a stakeholder at a
synthetic logistics company. Questions reveal verified facts; solution-first
questions add assumptions instead. The call ends with a problem-statement draft
that is scored against the facts actually verified. Deterministic: the same moves
produce the same transcript, so scores are reproducible.

Run interactively:  python3 discovery_sim.py
Import for scoring: from discovery_sim import Simulation, ASK_SOLUTION_PENALTY
"""

FACTS = ("problem", "evidence", "frequency", "outcome", "decider")

QUESTIONS = {
    "q_walkthrough": {
        "text": "Walk me through the last time this work happened end to end.",
        "reveals": ("problem",),
        "answer": ("We get around forty inbound freight exception emails a day. Someone "
                   "pastes details into the dispatch sheet, then chases the carrier by phone."),
    },
    "q_frequency": {
        "text": "How often does that happen, and where does it show up?",
        "reveals": ("frequency",),
        "answer": ("Roughly forty a day. We know because our team lead counts them in a "
                   "weekly sheet she has kept since March."),
    },
    "q_evidence": {
        "text": "Where does that number come from - could we look at it together?",
        "reveals": ("evidence",),
        "answer": ("The weekly sheet, and the shared mailbox search. You can see both; the "
                   "sheet lives in the dispatch folder."),
    },
    "q_outcome": {
        "text": "If this pain were gone, what would change for your team?",
        "reveals": ("outcome",),
        "answer": ("Dispatch would stop losing the first hour of the shift to re-keying, and "
                   "carriers would get answers the same morning instead of next day."),
    },
    "q_decider": {
        "text": "Who else feels this, and who would approve work on it?",
        "reveals": ("decider",),
        "answer": ("The dispatch lead feels it most. The ops director approves any spend; "
                   "she asked for the weekly sheet in the first place."),
    },
    "q_solution_chatbot": {
        "text": "Would an AI assistant that reads the emails fix this?",
        "reveals": (),
        "assumption": "ai-assistant-proposal",
        "answer": ("Maybe? Honestly I mostly want the first hour back. Would it be reliable "
                   "with the messy carrier formats?"),
    },
    "q_solution_integration": {
        "text": "Should we just integrate the carrier portals directly?",
        "reveals": (),
        "assumption": "integration-proposal",
        "answer": ("The carriers will not give us API access just for this - we asked one "
                   "last year. Email is the interface they actually use."),
    },
}

DRAFTS = {
    "draft_good": {
        "text": "Dispatch loses the first hour of each shift re-keying ~40 daily freight "
                "exception emails and chasing carriers; verified against the team lead's "
                "weekly count sheet and the shared mailbox; the ops director decides.",
        "requires": FACTS,
    },
    "draft_solution": {
        "text": "The customer needs an AI assistant that reads exception emails.",
        "requires": (),
        "assumption": "ai-assistant-proposal",
    },
}

ASK_SOLUTION_PENALTY = 1


class Simulation:
    """One discovery call. ask() reveals facts or records assumptions; finish() scores."""

    def __init__(self):
        self.verified = set()
        self.assumptions = set()
        self.transcript = []
        self.question_count = 0

    def ask(self, question_id):
        """Ask one question; returns (question, answer). Unknown ids raise KeyError."""
        question = QUESTIONS[question_id]
        self.question_count += 1
        for fact in question["reveals"]:
            self.verified.add(fact)
        if question.get("assumption"):
            self.assumptions.add(question["assumption"])
        self.transcript.append((question["text"], question["answer"]))
        return question["text"], question["answer"]

    def missing_facts(self):
        """Facts a complete problem statement still needs."""
        return tuple(f for f in FACTS if f not in self.verified)

    def finish(self, draft_id="draft_good"):
        """Write the problem-statement draft; returns a scored result dict."""
        draft = DRAFTS[draft_id]
        missing = self.missing_facts()
        score = len(self.verified) - ASK_SOLUTION_PENALTY * len(self.assumptions)
        complete = (not missing) and draft_id == "draft_good"
        return {
            "draft": draft["text"],
            "verified_facts": sorted(self.verified),
            "missing_facts": list(missing),
            "assumptions": sorted(self.assumptions),
            "questions_asked": self.question_count,
            "score": score,
            "complete": complete,
            "verdict": ("problem statement grounded in verified facts"
                        if complete else
                        "incomplete: " + ", ".join(missing) if missing else
                        "draft restates a solution, not the verified problem"),
        }


def play():
    """Terminal loop for a human learner; the API above is the tested surface."""
    sim = Simulation()
    print("Discovery call: operations lead, synthetic logistics company.")
    while True:
        print("\n0. Write the problem statement and end the call")
        for number, key in enumerate(QUESTIONS, start=1):
            print(f"{number}. {QUESTIONS[key]['text']}")
        choice = input("Choose: ").strip()
        if choice == "0":
            result = sim.finish()
            for fact in result["verified_facts"]:
                print("verified:", fact)
            for assumption in result["assumptions"]:
                print("assumption made:", assumption)
            if result["missing_facts"]:
                print("missing:", ", ".join(result["missing_facts"]))
            print("verdict:", result["verdict"])
            return
        keys = list(QUESTIONS)
        if choice.isdigit() and 1 <= int(choice) <= len(keys):
            question, answer = sim.ask(keys[int(choice) - 1])
            print("FDE:", question)
            print("Stakeholder:", answer)
        else:
            print("Pick a listed number.")


if __name__ == "__main__":
    play()
