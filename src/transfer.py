"""
Behavioral transfer module.

Implements the behavioral transfer mechanism documented by Luo et al. (2026)
in the AI-agent context, adapted to the legal-institutional domain. Transfer
between regulator and regulated populations through repeated interaction
amplifies the equilibrium-sustaining mechanism.

The implementation here is illustrative. The canonical SNMS engine uses a
richer transfer model (with directional weighting, decay, and saturation)
that is not exposed in this repository.
"""

from __future__ import annotations
import numpy as np
from typing import List
from .agents import Agent


def update_transfer(agents: List[Agent], rng: np.random.Generator) -> None:
    """
    Update behavioral transfer coefficients across pairs of interacting agents.

    In the demonstration model, transfer is approximated as a slow drift of
    each agent's transfer coefficient toward the lock-in-weighted mean of the
    population, modeling the convergence dynamic documented in Luo et al.
    """
    if not agents:
        return

    weights = np.array([a.lockin for a in agents])
    if weights.sum() == 0:
        return

    weighted_mean = float(np.average(
        [a.lockin for a in agents], weights=weights
    ))

    for agent in agents:
        # Slow convergence with small noise term
        agent.transfer = 0.95 * agent.transfer + 0.05 * weighted_mean
        agent.transfer += rng.normal(0, 0.005)
        agent.transfer = float(np.clip(agent.transfer, 0.0, 1.0))


def aggregate_transfer(agents: List[Agent]) -> float:
    """Mean transfer coefficient across the population. Diagnostic only."""
    if not agents:
        return 0.0
    return float(np.mean([a.transfer for a in agents]))
