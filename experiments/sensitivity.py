"""
Sensitivity analysis on key parameters.

See Section 8.6 of the paper for the full specification.

This script perturbs the dirigent-cohort lock-in mean across a range of
plausible values, holding other parameters fixed. The expected pattern:
the gap between Conditions 1 and 3 widens with higher dirigent lock-in,
and narrows as dirigent lock-in approaches the rotated value.
"""

import sys
from pathlib import Path
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import json
import numpy as np
from src.simulation import run_monte_carlo
from src.conditions import CONDITION_1, CONDITION_3
from src.metrics import summarize_run


def load_calibration_with_dirigent_lockin(mean: float, sd: float = 0.15) -> dict:
    """Load calibration and override dirigent lock-in distribution."""
    repo_root = Path(__file__).resolve().parents[1]
    with open(repo_root / "data" / "calibration.json", "r", encoding="utf-8") as f:
        cal = json.load(f)
    cal["lockin_distribution_demo"]["governing_legislator"] = {"mean": mean, "sd": sd}
    cal["lockin_distribution_demo"]["constitutional_court_justice"] = {"mean": mean, "sd": sd}
    return cal


def main():
    print("Sensitivity analysis: dirigent-cohort lock-in mean varied")
    print(f"{'Dirigent lambda':<20}{'Cond 1 SS':<15}{'Cond 3 SS':<15}{'Gap':<10}")

    rows = []
    for lockin_mean in [0.45, 0.55, 0.65, 0.75, 0.80]:
        cal = load_calibration_with_dirigent_lockin(lockin_mean)

        runs_1 = run_monte_carlo(CONDITION_1, n_seeds=3, calibration=cal)
        runs_3 = run_monte_carlo(CONDITION_3, n_seeds=3, calibration=cal)

        ss_1 = np.mean([summarize_run(r)["steady_state_adoption"] for r in runs_1])
        ss_3 = np.mean([summarize_run(r)["steady_state_adoption"] for r in runs_3])
        gap = ss_3 - ss_1

        print(f"{lockin_mean:<20.2f}{ss_1:<15.3f}{ss_3:<15.3f}{gap:<10.3f}")
        rows.append({"dirigent_lambda": lockin_mean, "cond1_ss": ss_1, "cond3_ss": ss_3, "gap": gap})

    return rows


if __name__ == "__main__":
    main()
