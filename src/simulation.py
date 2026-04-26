"""
Simulation main loop.

Runs a single experimental condition for the specified number of rounds,
across multiple Monte Carlo seeds. Returns per-round metrics for analysis.

The simulation logic implemented here is a reduced-form approximation of the
canonical SNMS engine. Internal calibrations of the canonical engine are
not exposed in this repository.
"""

from __future__ import annotations
import numpy as np
from typing import Dict, List
from .agents import (
    Agent, build_population, load_calibration,
    STRATEGY_PARTIAL_COMPLIANCE, STRATEGY_FULL_COMPLIANCE,
    STRATEGY_REVERSAL_ACTION,
)
from .conditions import Condition
from .lockin import accumulate_trajectory
from .transfer import update_transfer
from .metrics import (
    adoption_rate, emergent_cli, equilibrium_stability,
)


def update_strategy(
    agent: Agent,
    condition: Condition,
    reform_active: bool,
    rng: np.random.Generator,
) -> int:
    """
    Update a single agent's strategy for the current round.

    Returns 1 if the agent initiated a reversal action this round, else 0.

    The decision rule is illustrative and reproduces the qualitative
    dynamics of the framework. The canonical SNMS engine uses a richer
    decision model with explicit intentional-level recursion that is
    not exposed here.
    """
    if not reform_active:
        agent.strategy = STRATEGY_PARTIAL_COMPLIANCE
        agent.strategy_history.append(agent.strategy)
        return 0

    payoff = agent.perceived_reform_payoff(
        normative_redesign=condition.normative_redesign,
        transition_engineering=condition.transition_engineering,
        structural_reset=condition.structural_reset,
        dirigent_rotation=condition.dirigent_rotation,
        autoref_reduction=condition.autoref_reduction,
    )

    # Convert payoff to probability via a logistic transform
    # Higher payoff = higher probability of full compliance
    p_adopt = 1.0 / (1.0 + np.exp(-6.0 * payoff))
    p_revert = 0.0

    # Probability of initiating reversal action: scales with negative payoff
    # for actor types with formal capacity to do so
    if agent.agent_type in (
        "constitutional_court_justice",
        "labor_confederation",
        "opposition_legislator",
    ) and payoff < -0.3:
        p_revert = min(0.10, abs(payoff) * 0.15)

    draw = rng.random()
    reversal_initiated = 0

    if draw < p_revert:
        agent.strategy = STRATEGY_REVERSAL_ACTION
        reversal_initiated = 1
    elif draw < p_revert + p_adopt:
        agent.strategy = STRATEGY_FULL_COMPLIANCE
    else:
        agent.strategy = STRATEGY_PARTIAL_COMPLIANCE

    agent.strategy_history.append(agent.strategy)
    return reversal_initiated


def run_simulation(
    condition: Condition,
    seed: int,
    calibration: Dict | None = None,
) -> List[Dict]:
    """
    Run one simulation for the given condition and seed.

    Returns a list of per-round metric dictionaries.
    """
    if calibration is None:
        calibration = load_calibration()

    rng = np.random.default_rng(seed)

    # Build population: rotate dirigents only under Condition 3
    population = build_population(
        rng,
        rotate_dirigents=condition.dirigent_rotation,
        calibration=calibration,
    )

    rounds = calibration["simulation"]["rounds"]
    reform_round = calibration["simulation"]["reform_introduction_round"]
    baseline_cli = calibration["_meta"]["target_cli"]

    rounds_data: List[Dict] = []
    cumulative_reversals = 0

    for r in range(rounds):
        reform_active = r >= reform_round

        # Update each agent's strategy
        round_reversals = 0
        for agent in population:
            round_reversals += update_strategy(
                agent, condition, reform_active, rng
            )
        cumulative_reversals += round_reversals

        # Update trajectory and transfer
        accumulate_trajectory(population, reform_active)
        update_transfer(population, rng)

        # Compute round metrics
        adoption = adoption_rate(population)
        reversal_rate = round_reversals / max(len(population), 1)
        cli = emergent_cli(baseline_cli, adoption, reversal_rate)
        stability = equilibrium_stability(population, window=20) if r >= 20 else 0.0

        rounds_data.append({
            "round": r,
            "reform_active": reform_active,
            "adoption": adoption,
            "round_reversals": round_reversals,
            "cumulative_reversals": cumulative_reversals,
            "emergent_cli": cli,
            "equilibrium_stability": stability,
        })

    return rounds_data


def run_monte_carlo(
    condition: Condition,
    n_seeds: int = 5,
    calibration: Dict | None = None,
) -> List[List[Dict]]:
    """
    Run the simulation n_seeds times with deterministic seeds 0..n-1.
    """
    return [
        run_simulation(condition, seed=s, calibration=calibration)
        for s in range(n_seeds)
    ]
