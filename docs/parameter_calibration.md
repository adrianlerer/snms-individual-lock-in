# Parameter Calibration

This document explains the rationale for the parameter values in `data/calibration.json`.

## Public parameters

The following parameters are public and are taken from prior published work:

- **Population size and type distribution** are documented in Lerer (2026, Zenodo Z10), Section 4.
- **Target CLI 0.89** is documented in the Constitutional Lock-in Index publication and confirmed in Lerer (2026, Zenodo Z12).
- **Simulation rounds and reform-introduction round** match the protocol in Z10.
- **Steady-state observation window** (rounds 80-100) is the standard protocol used in Z10.

## Demonstration parameters (lock-in distributions)

The lock-in distributions in `lockin_distribution_demo` are illustrative values that produce the qualitative pattern reported in Section 8 of the paper.

The rationale for the relative ordering of the means is as follows:

- **Labor confederations (0.75)** have the highest mean because they have the most direct accumulated trajectory in the regulated regime.
- **Constitutional Court justices and governing legislators (0.65)** are calibrated equally because both populations are deeply embedded in the regime through repeated decision-making over time.
- **Regulated firms (0.60)** have a moderate mean reflecting cross-firm heterogeneity in compliance trajectories. The wider standard deviation (0.25) captures this heterogeneity.
- **Opposition legislators (0.55)** are slightly lower because their distance from active rule-making during opposition periods reduces (though does not eliminate) their accumulated trajectory.
- **Regulator (0.50)** is calibrated at the population midpoint.
- **Citizens (0.20)** have the lowest mean because most citizens do not directly accumulate regulated trajectories at the scale of regulated economic actors.

These values are for demonstration. The full empirical calibration of individual lock-in distributions is part of ongoing research and is not released in this repository.

## Rotated dirigent distribution

Under Condition 3, the governing legislator cohort is replaced by a synthetic cohort with lock-in distribution N(0.20, 0.10). This represents the cohort effect documented historically in cases such as the Italian post-Mani Pulite legislative renewal of 1992-1994 and the Chilean post-Pinochet democratic transition. Both cases produced periods in which legislative drafting was concentrated in actors whose accumulated trajectory was incompatible with the regime being reformed.

## Behavioral transfer parameters

The transfer coefficient calibration is anchored to the median Spearman correlation of |rho| = 0.067 reported by Luo et al. (2026) for matched human-agent pairs. This is the most conservative anchor in the empirically documented range; it biases the experiment against the framework's predictions and strengthens any positive findings.

## Sensitivity

The principal results are robust to perturbation of the lock-in distribution parameters within the empirically plausible range. See `experiments/sensitivity.py` and Section 8.6 of the paper for details.
