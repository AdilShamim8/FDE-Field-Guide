"""Tests for the discovery simulation: facts, assumptions, scoring."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from customer.simulation.discovery_sim import ASK_SOLUTION_PENALTY, FACTS, Simulation


def full_call(sim):
    """Ask the five ladder questions in the order the chapter teaches."""
    for question in ("q_walkthrough", "q_frequency", "q_evidence",
                     "q_outcome", "q_decider"):
        sim.ask(question)
    return sim


def test_five_ladder_questions_verify_every_fact():
    sim = full_call(Simulation())
    assert set(sim.verified) == set(FACTS)
    assert sim.question_count == 5


def test_complete_call_scores_full_and_clean():
    result = full_call(Simulation()).finish()
    assert result["complete"] is True
    assert result["score"] == 5
    assert result["missing_facts"] == []
    assert result["assumptions"] == []


def test_solution_question_creates_assumption_not_fact():
    sim = Simulation()
    sim.ask("q_solution_chatbot")
    assert sim.verified == set()
    assert sim.assumptions == {"ai-assistant-proposal"}


def test_assumptions_reduce_score():
    sim = full_call(Simulation())
    sim.ask("q_solution_integration")
    result = sim.finish()
    assert result["score"] == 5 - ASK_SOLUTION_PENALTY
    assert result["complete"] is True


def test_finish_names_missing_facts():
    sim = Simulation()
    sim.ask("q_walkthrough")
    result = sim.finish()
    assert result["complete"] is False
    assert "evidence" in result["missing_facts"]
    assert "decider" in result["missing_facts"]
    assert result["verdict"].startswith("incomplete")


def test_solution_draft_is_not_a_problem_statement():
    sim = full_call(Simulation())
    result = sim.finish("draft_solution")
    assert result["complete"] is False
    assert "solution" in result["verdict"]


def test_same_moves_same_transcript():
    one, two = full_call(Simulation()), full_call(Simulation())
    assert one.transcript == two.transcript
    assert one.finish() == two.finish()
