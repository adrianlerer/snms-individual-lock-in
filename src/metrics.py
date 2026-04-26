"""
Outcome measures: adoption rate, reversal frequency, emergent CLI,
equilibrium stability.

See Section 8.4 of the paper for the full specification.
"""

from __future__ import annotations
import numpy as np
from typing import List, Dict
from .agents import Agent, STRATEGY_FULL_COMPLIANCE, STRATEGY_REVERSAL_ACTION


def adoption_rate(agents: List[Agent], target_type: str = "regulated_firm") -> float:
    """
    Fraction of agents (default: regulated firms) operating under the new
    regulatory framework.
    """
    relevant = [a for a in agents if a.agent_type == target_type]
    if not relevant:
        return 0.0
    adopting = sum(1 for a in relevant if a.strategy == STRATEGY_FULL_COMPLIANCE)
    return adopting / len(relevant)


def cumulative_reversals(reversal_log: List[int]) -> int:
    """Total reversal actions logged across all rounds so far."""
    return sum(reversal_log)


def emergent_cli(
    baseline_cli: float,
    adoption_rate_value: float,
    reversal_rate: float,
) -> float:
    """
    Reduced-form emergent CLI estimator.

    The canonical CLI is computed from five institutional components in the
    full SNMS engine. Here we use a simplified estimator: CLI declines with
    sustained adoption and rises with reversal frequency.
    """
    # Adoption pulls CLI down; reversals pull it back up
    delta = -0.40 * adoption_rate_value + 0.30 * reversal_rate
    estimated = baseline_cli + delta
    return float(np.clip(estimated, 0.0, 1.0))


def equilibrium_stability(agents: List[Agent], window: int = 20) -> float:
    """
    Variance of agent strategies across the final `window` rounds.

    Lower values = stable equilibrium; higher values = ongoing contestation.
    Returns a value in [0, 1].
    """
    if not agents:
        return 0.0

    variances = []
    for agent in agents:
        if len(agent.strategy_history) < window:
            continue
        recent = agent.strategy_history[-window:]
        # Encode as 0/1 for variance calculation
        encoded = [1 if s == STRATEGY_FULL_COMPLIANCE else 0 for s in recent]
        variances.append(float(np.var(encoded)))

    if not variances:
        return 0.0

    return float(np.mean(variances))


def summarize_run(
    rounds_data: List[Dict],
    steady_state_window: tuple = (80, 100),
) -> Dict:
    """
    Compute summary statistics from a single simulation run.
    """
    start, end = steady_state_window
    steady = rounds_data[start:end]

    return {
        "peak_adoption":            max(r["adoption"] for r in rounds_data),
        "peak_round":               max(range(len(rounds_data)), key=lambda i: rounds_data[i]["adoption"]),
        "steady_state_adoption":    float(np.mean([r["adoption"] for r in steady])),
        "steady_state_adoption_sd": float(np.std([r["adoption"] for r in steady])),
        "cumulative_reversals":     rounds_data[-1]["cumulative_reversals"],
        "final_emergent_cli":       rounds_data[-1]["emergent_cli"],
        "equilibrium_stability":    rounds_data[-1]["equilibrium_stability"],
    }
