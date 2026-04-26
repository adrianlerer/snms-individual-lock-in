# Interpreting Results

This document explains how to read the output of the simulation runs.

## Output files

After running `python experiments/run_all.py`, the following files are generated:

| File | Contents |
|---|---|
| `data/results_condition_1.csv` | Per-round metrics for Condition 1, all 5 seeds |
| `data/results_condition_2.csv` | Per-round metrics for Condition 2, all 5 seeds |
| `data/results_condition_3.csv` | Per-round metrics for Condition 3, all 5 seeds |
| `data/results_summary.csv` | Across-condition summary statistics |
| `figures/fig_adoption_trajectories.png` | Mean adoption rate per round, per condition |
| `figures/fig_emergent_cli.png` | Mean emergent CLI per round, per condition |

## Per-round CSV columns

| Column | Description |
|---|---|
| `condition` | Condition name |
| `seed` | Monte Carlo seed (0-4) |
| `round` | Simulation round (0-99) |
| `reform_active` | True from round 5 onward |
| `adoption` | Fraction of regulated firms adopting reform |
| `round_reversals` | Reversal actions initiated this round |
| `cumulative_reversals` | Total reversals through this round |
| `emergent_cli` | Reduced-form CLI estimate |
| `equilibrium_stability` | Variance of strategies over last 20 rounds |

## Expected qualitative patterns

The simulation should reproduce the following patterns reported in Section 8.5 of the paper:

1. **Condition 1 < Condition 2 < Condition 3 in steady-state adoption.** This ordinal ranking is the framework's central prediction.
2. **Reversal frequency monotonically decreases from Condition 1 to Condition 3.** The transition mechanisms in Condition 2 reduce immediate population resistance; the full protocol in Condition 3 substantially eliminates reversal pressure.
3. **Emergent CLI declines monotonically with the number of conditions implemented.** Final CLI in Condition 3 should be at least 0.15 lower than baseline.
4. **Equilibrium stability returns toward baseline variance under Condition 1, remains intermediate under Condition 2, and reaches a new stable equilibrium under Condition 3.**

## Numerical magnitudes

The numerical values produced by this demonstration model may differ from the values reported in the paper because the model is reduced-form and does not implement the full canonical SNMS engine.

What should match:
- The ordinal ranking of conditions.
- The direction of each metric's change across conditions.
- The qualitative shape of the adoption trajectories (peak in early rounds, decay or stabilization in later rounds).

What may differ:
- Exact magnitudes of peak adoption, steady-state adoption, and emergent CLI.
- Exact reversal counts.

For canonical numerical results, consult the paper directly.

## Sensitivity analysis

`python experiments/sensitivity.py` runs the perturbation analysis on dirigent-cohort lock-in mean. Expected pattern: the gap between Conditions 1 and 3 widens with higher dirigent lock-in, and narrows as dirigent lock-in approaches the rotated value.

This is the empirical signature of the framework's central claim that the auto-referential dimension's importance scales with dirigent-cohort lock-in.
