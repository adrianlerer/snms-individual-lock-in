"""
Experiment: Condition 3 (Five-condition simultaneous protocol).

Tests Hypothesis 3: A reform protocol implementing all five conditions
simultaneously will produce sustained equilibrium displacement.
"""

import sys
from pathlib import Path
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import numpy as np
from src.simulation import run_monte_carlo
from src.conditions import CONDITION_3
from src.metrics import summarize_run


def main():
    print(f"Running {CONDITION_3.description()}")
    runs = run_monte_carlo(CONDITION_3, n_seeds=5)
    summaries = [summarize_run(r) for r in runs]

    peak = np.mean([s["peak_adoption"] for s in summaries])
    peak_sd = np.std([s["peak_adoption"] for s in summaries])
    steady = np.mean([s["steady_state_adoption"] for s in summaries])
    steady_sd = np.std([s["steady_state_adoption"] for s in summaries])
    reversals = np.mean([s["cumulative_reversals"] for s in summaries])
    cli = np.mean([s["final_emergent_cli"] for s in summaries])

    cli_reduction = 0.89 - cli

    print(f"  Peak adoption:           {peak:.3f} (SD = {peak_sd:.3f})")
    print(f"  Steady-state adoption:   {steady:.3f} (SD = {steady_sd:.3f})")
    print(f"  Cumulative reversals:    {reversals:.1f}")
    print(f"  Final emergent CLI:      {cli:.3f}")
    print(f"  CLI reduction:           {cli_reduction:.3f}")
    print(f"  H3 confirmed:            {steady > 0.60 and cli_reduction > 0.15}")

    return summaries


if __name__ == "__main__":
    main()
