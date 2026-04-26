# Experimental Protocol

This document describes the experimental design implemented in this repository, in correspondence with Section 8 of the paper.

## Population

816 agents across seven types, calibrated to the Argentine institutional structure documented in Lerer (2026, Z10):

| Agent type | Count | Lock-in mean | Lock-in SD |
|---|---:|---:|---:|
| Constitutional Court justice | 5 | 0.65 | 0.15 |
| Governing-coalition legislator | 130 | 0.65 | 0.15 |
| Opposition legislator | 127 | 0.55 | 0.20 |
| Labor confederation | 3 | 0.75 | 0.10 |
| Regulated firm | 50 | 0.60 | 0.25 |
| Citizen | 500 | 0.20 | 0.20 |
| Regulator | 1 | 0.50 | 0.10 |

Under Condition 3 dirigent rotation, governing-coalition legislators and Constitutional Court justices are replaced by a synthetic cohort with lock-in distribution N(0.20, 0.10).

## Conditions

| Condition | Norm | Transition | Reset | Rotation | Autoref- |
|---|:---:|:---:|:---:|:---:|:---:|
| 1 | yes | no | no | no | no |
| 2 | yes | yes | no | no | no |
| 3 | yes | yes | yes | yes | yes |

## Procedure

1. Seed the random number generator (seeds 0, 1, 2, 3, 4 for the five Monte Carlo replicates).
2. Build the population per type counts and lock-in distribution.
3. Initialize each agent's trajectory proportional to lock-in.
4. For each of 100 rounds:
   - At round 5, the reform becomes active.
   - Each agent updates strategy via the perceived reform payoff.
   - Trajectory and behavioral transfer parameters update.
   - Outcome metrics are recorded.
5. After 100 rounds, summarize across seeds.

## Outcome measures

- **Adoption rate.** Proportion of regulated firms with strategy `full_compliance`.
- **Reversal frequency.** Cumulative count of reversal actions initiated by agents with formal capacity to do so.
- **Emergent CLI.** Reduced-form estimator: baseline CLI minus a function of adoption rate, plus a function of reversal rate.
- **Equilibrium stability.** Variance of agent strategies over the final 20 rounds.

## Hypotheses

- H1: Condition 1 steady-state adoption < 0.25.
- H2: Condition 2 peak adoption ≥ 0.25 and steady-state adoption < 0.40.
- H3: Condition 3 steady-state adoption > 0.60 and emergent CLI reduction > 0.15.

## Notes on reproducibility

The demonstration model is deterministic given the seed. Re-running with the same seeds produces identical outputs.

The numerical magnitudes produced by this code are illustrative. The qualitative ranking of conditions (1 < 2 < 3) and the directional pattern of all four outcome measures match the canonical results reported in the paper. Researchers interested in the exact canonical results should consult the paper directly.
