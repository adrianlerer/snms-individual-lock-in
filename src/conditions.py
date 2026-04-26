"""
Three experimental conditions corresponding to three reform protocols.

Condition 1: Normative redesign only.
Condition 2: Normative redesign plus transition engineering.
Condition 3: Five-condition simultaneous protocol.

See Section 8.3 of the paper for the full specification.
"""

from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class Condition:
    """Configuration of a reform protocol."""
    name: str
    normative_redesign:    bool
    transition_engineering: bool
    structural_reset:       bool
    dirigent_rotation:      bool
    autoref_reduction:      bool

    def description(self) -> str:
        flags = []
        if self.normative_redesign:    flags.append("norm")
        if self.transition_engineering: flags.append("transition")
        if self.structural_reset:       flags.append("reset")
        if self.dirigent_rotation:      flags.append("rotation")
        if self.autoref_reduction:      flags.append("autoref-")
        return f"{self.name}: " + " + ".join(flags)


CONDITION_1 = Condition(
    name="Condition 1",
    normative_redesign=True,
    transition_engineering=False,
    structural_reset=False,
    dirigent_rotation=False,
    autoref_reduction=False,
)

CONDITION_2 = Condition(
    name="Condition 2",
    normative_redesign=True,
    transition_engineering=True,
    structural_reset=False,
    dirigent_rotation=False,
    autoref_reduction=False,
)

CONDITION_3 = Condition(
    name="Condition 3",
    normative_redesign=True,
    transition_engineering=True,
    structural_reset=True,
    dirigent_rotation=True,
    autoref_reduction=True,
)

ALL_CONDITIONS = [CONDITION_1, CONDITION_2, CONDITION_3]
