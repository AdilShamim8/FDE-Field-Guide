"""Deployment ROI calculator with explicit assumptions and sensitivity bands.

Pure Python, no dependencies. The design rule from the gap register (G1): a
calculator that prints one number hides the assumptions that dominate it, so
this one (a) requires every input to carry a SOURCE - measured, scenario, or
estimate - (b) computes a payback RANGE by running low/high input variants,
and (c) refuses to compute when inputs are missing sources.

It does not predict anything. Given inputs a user supplies (with their own
sources), it does arithmetic transparently. The companion chapter is
customer/07-deployment-economics.md.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

MEASURED = "measured"       # pulled from a named system, on a named date
SCENARIO = "scenario"       # an input from a teaching scenario / case study
ESTIMATE = "estimate"       # an engineering judgment, with a stated basis


class MissingSource(ValueError):
    """An input without a source label cannot participate in the arithmetic."""


@dataclass
class Input:
    name: str
    value: float
    unit: str
    source: str                      # MEASURED / SCENARIO / ESTIMATE
    basis: str                       # where the number comes from, one line
    low: Optional[float] = None      # sensitivity variant; defaults to value
    high: Optional[float] = None

    def __post_init__(self):
        if self.source not in (MEASURED, SCENARIO, ESTIMATE):
            raise MissingSource(
                f"{self.name}: source must be {MEASURED}, {SCENARIO}, or {ESTIMATE}")
        if self.low is None:
            self.low = self.value
        if self.high is None:
            self.high = self.value
        if not (self.low <= self.value <= self.high):
            raise ValueError(f"{self.name}: low <= value <= high violated")

    def variants(self) -> Tuple[float, float, float]:
        return self.low, self.value, self.high


@dataclass
class Deployment:
    """One deployment's economics: costs and one or more benefit streams."""
    name: str
    implementation_cost: Input       # one-time, currency
    monthly_run_cost: Input          # recurring, currency per month
    maint_hours_per_month: Input     # engineering hours per month
    maint_hour_cost: Input          # currency per hour
    inputs: Dict[str, Input] = field(default_factory=dict)

    def add_benefit(self, key: str, input_: Input):
        self.inputs[key] = input_

    def monthly_cost(self) -> float:
        return self.monthly_run_cost.value + \
            self.maint_hours_per_month.value * self.maint_hour_cost.value

    def monthly_benefit(self) -> float:
        return sum(inp.value for inp in self.inputs.values())

    def payback_months(self) -> Optional[float]:
        net = self.monthly_benefit() - self.monthly_cost()
        if net <= 0:
            return None
        return self.implementation_cost.value / net

    def sensitivity(self) -> Dict[str, float]:
        """Payback range across the low/high variants of every input.

        For each variant axis, only that input moves; the reported range is the
        min and max over all combinations, so it shows which assumption the
        result is actually sensitive to.
        """
        axes = [self.implementation_cost, self.monthly_run_cost,
                self.maint_hours_per_month, self.maint_hour_cost,
                *self.inputs.values()]
        best, worst = float("inf"), 0.0
        import itertools
        for combo in itertools.product(*[a.variants() for a in axes]):
            impl, run, hours, hour_cost = combo[0], combo[1], combo[2], combo[3]
            benefits = sum(combo[4:])
            # monthly cost variant
            monthly_cost = run + hours * hour_cost
            denom = benefits - monthly_cost
            if denom <= 0:
                worst = float("inf")     # a variant where it never pays back
                continue
            payback = impl / denom
            best = min(best, payback)
            worst = max(worst, payback)
        return {"best_months": None if best == float("inf") else round(best, 1),
                "worst_months": None if worst == float("inf") else round(worst, 1)}

    def source_table(self) -> List[str]:
        rows = [f"{self.name} economics - every input and its source"]
        for label, inp in [("implementation cost", self.implementation_cost),
                           ("monthly run cost", self.monthly_run_cost),
                           ("maintenance hours/month", self.maint_hours_per_month),
                           ("maintenance hour cost", self.maint_hour_cost),
                           *[(k, v) for k, v in self.inputs.items()]]:
            rows.append(f"  {label}: {inp.value} {inp.unit} [{inp.source}] - {inp.basis}")
        return rows

    def report(self) -> str:
        lines = self.source_table()
        payback = self.payback_months()
        band = self.sensitivity()
        lines.append(f"  monthly cost: {self.monthly_cost():.0f}")
        lines.append(f"  monthly benefit: {self.monthly_benefit():.0f}")
        lines.append(f"  point payback: " +
                     ("never (benefit <= 0)" if payback is None else f"{payback:.1f} months"))
        best = band['best_months']
        worst = band['worst_months']
        lines.append(f"  sensitivity band: " +
                     (f"{best} to {worst} months" if best is not None and worst is not None
                      else "unbounded: some variant never pays back"))
        lines.append("  NOTE: arithmetic over user-supplied inputs; not a prediction")
        return "\n".join(lines)


def demo():
    """Scenario inputs from the Meridian case study (all SCENARIO source)."""
    d = Deployment(
        name="Meridian assistant (synthetic scenario)",
        implementation_cost=Input("implementation", 4 * 5 * 40 * 55, "currency",
                                   SCENARIO, "4 engineer-weeks at loaded 55/hour"),
        monthly_run_cost=Input("run cost", 20, "currency/month", SCENARIO,
                               "one small process, customer-run"),
        maint_hours_per_month=Input("maintenance", 6, "hours", ESTIMATE,
                                    "corpus review plus eval upkeep"),
        maint_hour_cost=Input("hour cost", 55, "currency", SCENARIO,
                               "same loaded rate as implementation"),
    )
    minutes_saved = 2.2            # 6.2 -> 4.0 target, ticket baseline
    questions_per_day = 14 * 40
    d.add_benefit("handle-time savings", Input(
        "handle time", minutes_saved / 60 * questions_per_day * 21 * 55,
        "currency/month", SCENARIO,
        "2.2 min saved x 560 questions/day x 21 days at agent loaded rate"))
    d.add_benefit("escalation savings", Input(
        "escalations", 0.06 * questions_per_day * 4 / 60 * 21 * 55,
        "currency/month", SCENARIO,
        "33.6 fewer escalations/day, 4 supervisor minutes each, 21 days, at 55/hour"))
    print(d.report())


if __name__ == "__main__":
    demo()
