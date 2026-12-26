"""Tests for the ROI calculator: sourcing, arithmetic, sensitivity, honesty."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from customer.roi.roi_calculator import (
    ESTIMATE, MEASURED, SCENARIO, Deployment, Input, MissingSource)


def make_deployment(**overrides):
    defaults = dict(
        name="test deployment",
        implementation_cost=Input("impl", 40_000, "cur", SCENARIO, "4 weeks of work"),
        monthly_run_cost=Input("run", 100, "cur/mo", SCENARIO, "process cost"),
        maint_hours_per_month=Input("maint", 4, "hours", ESTIMATE, "monthly upkeep"),
        maint_hour_cost=Input("rate", 50, "cur", SCENARIO, "loaded rate"),
    )
    defaults.update(overrides)
    return Deployment(**defaults)


def test_input_requires_valid_source():
    with pytest.raises(MissingSource):
        Input("x", 1.0, "unit", "vibes", "no basis")
    Input("x", 1.0, "unit", MEASURED, "ticket query 2026-12-26")   # fine


def test_payback_arithmetic():
    d = make_deployment()
    d.add_benefit("savings", Input("b", 5_000, "cur/mo", SCENARIO, "measured time"))
    # monthly cost = 100 + 4*50 = 300; benefit 5000; payback = 40000 / 4700
    assert d.payback_months() == pytest.approx(40000 / 4700, rel=0.001)


def test_zero_benefit_means_never():
    d = make_deployment()
    assert d.payback_months() is None


def test_sensitivity_band_brackets_point_estimate():
    d = make_deployment(
        implementation_cost=Input("impl", 40_000, "cur", SCENARIO, "x",
                                  low=30_000, high=50_000))
    d.add_benefit("savings", Input("b", 5_000, "cur/mo", SCENARIO, "y",
                                    low=3_000, high=7_000))
    band = d.sensitivity()
    assert band["best_months"] < d.payback_months() < band["worst_months"]


def test_band_is_unbounded_when_a_variant_never_pays():
    d = make_deployment()
    d.add_benefit("savings", Input("b", 400, "cur/mo", SCENARIO, "y",
                                   low=100, high=700))
    # monthly cost 300; low benefit 100 -> never pays
    assert d.sensitivity()["worst_months"] is None


def test_source_table_shows_every_input_with_its_source():
    d = make_deployment()
    d.add_benefit("savings", Input("b", 5_000, "cur/mo", MEASURED, "tickets"))
    table = "\n".join(d.source_table())
    assert "[scenario]" in table and "[measured]" in table and "[estimate]" in table
    assert "4 weeks of work" in table


def test_report_states_it_is_not_a_prediction():
    d = make_deployment()
    d.add_benefit("savings", Input("b", 5_000, "cur/mo", SCENARIO, "y"))
    assert "not a prediction" in d.report()


def test_monthly_cost_uses_maintenance_hours():
    d = make_deployment()
    assert d.monthly_cost() == 100 + 4 * 50
