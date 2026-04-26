"""
Agent classes and population construction.

This module instantiates the 816-agent population documented in Lerer (2026, Z10).
Each agent carries a base type and two parameters specific to this paper:
individual lock-in (lambda) and behavioral transfer coefficient (tau).

The reduced-form behavior implemented here demonstrates the qualitative
dynamics reported in the paper. The full canonical SNMS agent dynamics
are not exposed in this repository.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List
import numpy as np
import json
from pathlib import Path


# Strategy space (simplified for demonstration)
STRATEGY_PARTIAL_COMPLIANCE = "partial"
STRATEGY_FULL_COMPLIANCE    = "full"
STRATEGY_REVERSAL_ACTION    = "reverse"


@dataclass
class Agent:
    """One agent in the synthetic population."""

    agent_id: int
    agent_type: str

    # Lock-in parameter (this paper's contribution)
    lockin: float

    # Behavioral transfer coefficient (this paper's contribution)
    transfer: float = 0.0

    # Current strategy
    strategy: str = STRATEGY_PARTIAL_COMPLIANCE

    # Trajectory accumulated under the regime, in arbitrary units.
    # Higher trajectory = more retrospective exposure under transparency reform.
    trajectory: float = 0.0

    # History of strategies for stability metric
    strategy_history: List[str] = field(default_factory=list)

    def perceived_reform_payoff(
        self,
        normative_redesign: bool,
        transition_engineering: bool,
        structural_reset: bool,
        dirigent_rotation: bool,
        autoref_reduction: bool,
    ) -> float:
        """
        Reduced-form payoff calculation.

        The structure here is illustrative. It captures the qualitative
        dynamics of the framework: lock-in penalizes reform adoption
        unless the reset condition is active, and the auto-referential
        reduction further increases adoption probability when the
        agent is in a rule-making position.

        Returns a scalar in roughly [-1, +1], where higher = more
        likely to adopt the reform strategy.
        """
        if not normative_redesign:
            return -1.0

        # Base payoff from forward compliance benefit (small positive)
        payoff = 0.10

        # Lock-in cost: agent's accumulated trajectory becomes exposed
        # under forward transparency. This is the core mechanism.
        exposure_cost = self.lockin * self.trajectory

        # Transition engineering reduces but does not eliminate exposure cost
        if transition_engineering:
            exposure_cost *= 0.7

        # Structural reset (bounded by exclusion of corruption) substantially
        # reduces exposure cost for actors whose trajectory is structural
        # rather than dolosively obtained
        if structural_reset:
            # Reset only applies to non-corrupt structural trajectory.
            # In the demo model, all trajectory is treated as structural;
            # in the canonical model, classification criteria apply.
            exposure_cost *= 0.2

        payoff -= exposure_cost

        # Dirigent rotation effect: applies to rule-making types.
        # Rotated dirigents have low lock-in by construction.
        # This is captured in population calibration, not here.

        # Auto-referential reduction effect: separates rule-drafting
        # from rule-application, reducing recursive folding.
        if autoref_reduction and self.agent_type in (
            "governing_legislator", "opposition_legislator",
            "constitutional_court_justice", "regulator"
        ):
            payoff += 0.15

        return float(np.clip(payoff, -1.0, 1.0))


def load_calibration(path: str = "data/calibration.json") -> Dict:
    """Load calibration JSON from disk."""
    repo_root = Path(__file__).resolve().parents[1]
    full_path = repo_root / path
    with open(full_path, "r", encoding="utf-8") as f:
        return json.load(f)


def build_population(
    rng: np.random.Generator,
    rotate_dirigents: bool = False,
    calibration: Dict | None = None,
) -> List[Agent]:
    """
    Build the 816-agent population.

    Parameters
    ----------
    rng : numpy.random.Generator
        Random number generator for deterministic sampling.
    rotate_dirigents : bool
        If True, replace governing-coalition legislators with a rotated
        cohort whose lock-in is drawn from the lower distribution.
        This implements Condition 3's dirigent rotation.
    calibration : dict or None
        Calibration dictionary. If None, loads from data/calibration.json.

    Returns
    -------
    list of Agent
    """
    if calibration is None:
        calibration = load_calibration()

    population: List[Agent] = []
    next_id = 0

    for agent_type, count in calibration["population"]["by_type"].items():
        # Determine lock-in distribution for this type
        if rotate_dirigents and agent_type == "governing_legislator":
            params = calibration["rotated_dirigent_lockin"]
        else:
            params = calibration["lockin_distribution_demo"][agent_type]

        mean = params["mean"]
        sd = params["sd"]

        for _ in range(count):
            lockin = float(np.clip(rng.normal(mean, sd), 0.0, 1.0))

            # Initial trajectory is proportional to lock-in.
            # Actors with high lock-in have accumulated more by definition.
            trajectory = lockin * (0.7 + 0.3 * rng.random())

            agent = Agent(
                agent_id=next_id,
                agent_type=agent_type,
                lockin=lockin,
                trajectory=trajectory,
            )
            population.append(agent)
            next_id += 1

    assert len(population) == calibration["population"]["total_agents"], (
        f"Expected {calibration['population']['total_agents']} agents, "
        f"got {len(population)}"
    )

    return population
