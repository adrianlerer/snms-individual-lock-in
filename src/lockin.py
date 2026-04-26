"""
Individual lock-in module.

The lock-in parameter represents an agent's accumulated trajectory of partial
compliance, which makes transparency-enhancing reforms retrospectively
self-exposing. See Section 3 of the paper for the full conceptual development.

This module provides helpers for trajectory accumulation and lock-in
adjustment over simulation rounds.
"""

from __future__ import annotations
import numpy as np
from typing import List
from .agents import Agent


def accumulate_trajectory(agents: List[Agent], reform_active: bool) -> None:
    """
    Update each agent's trajectory at the end of a simulation round.

    Trajectory accumulates while the agent maintains partial compliance under
    the pre-reform regime. Under reform, accumulation stops or reverses
    depending on the agent's strategy.

    The dynamics here are illustrative. The canonical SNMS engine uses
    a richer trajectory model that is not exposed in this repository.
    """
    for agent in agents:
        if not reform_active:
            # Pre-reform: partial-compliance agents accumulate slowly
            if agent.strategy == "partial":
                agent.trajectory += 0.005
        else:
            # Post-reform: full-compliance agents stop accumulating
            if agent.strategy == "full":
                pass  # frozen
            elif agent.strategy == "partial":
                # Continued partial compliance under reform: small additional
                # accumulation reflecting non-compliance with new rules
                agent.trajectory += 0.003


def aggregate_lockin(agents: List[Agent]) -> float:
    """Mean lock-in across the population. Diagnostic only."""
    if not agents:
        return 0.0
    return float(np.mean([a.lockin for a in agents]))


def aggregate_trajectory(agents: List[Agent]) -> float:
    """Mean accumulated trajectory across the population. Diagnostic only."""
    if not agents:
        return 0.0
    return float(np.mean([a.trajectory for a in agents]))
