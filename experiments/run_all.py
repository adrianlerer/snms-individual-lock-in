"""
Master runner: executes all three conditions, writes per-round metrics to CSV,
and generates summary figures.

Usage:
    python experiments/run_all.py

Expected runtime: approximately 90 seconds on standard hardware.
"""

from __future__ import annotations
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.simulation import run_monte_carlo
from src.conditions import ALL_CONDITIONS
from src.metrics import summarize_run


REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"
FIG_DIR = REPO_ROOT / "figures"


def write_per_round_csv(condition_name: str, all_runs: list, out_path: Path) -> None:
    """Write per-round metrics across all seeds to a single CSV file."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "condition", "seed", "round", "reform_active",
                "adoption", "round_reversals", "cumulative_reversals",
                "emergent_cli", "equilibrium_stability",
            ],
        )
        writer.writeheader()
        for seed_idx, run_data in enumerate(all_runs):
            for record in run_data:
                row = {"condition": condition_name, "seed": seed_idx, **record}
                writer.writerow(row)


def write_summary_csv(rows: list, out_path: Path) -> None:
    """Write across-condition summary CSV."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def plot_adoption_trajectories(all_results: dict, out_path: Path) -> None:
    """Plot mean adoption rate per round for each condition."""
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = {"Condition 1": "#cc4444", "Condition 2": "#cc8844", "Condition 3": "#44aa44"}

    for cond_name, runs in all_results.items():
        n_rounds = len(runs[0])
        adoption_matrix = np.array([
            [round_data["adoption"] for round_data in run] for run in runs
        ])
        mean = adoption_matrix.mean(axis=0)
        sd = adoption_matrix.std(axis=0)
        rounds = np.arange(n_rounds)
        ax.plot(rounds, mean, label=cond_name, color=colors.get(cond_name, "gray"), linewidth=2)
        ax.fill_between(rounds, mean - sd, mean + sd, alpha=0.15, color=colors.get(cond_name, "gray"))

    ax.set_xlabel("Simulation round")
    ax.set_ylabel("Adoption rate (regulated firms)")
    ax.set_title("Reform adoption trajectory by experimental condition\n(mean across 5 Monte Carlo seeds, +/- 1 SD)")
    ax.axvline(x=5, color="gray", linestyle="--", alpha=0.5, label="Reform introduction")
    ax.set_ylim(0, 1)
    ax.legend(loc="upper right")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def plot_emergent_cli(all_results: dict, out_path: Path) -> None:
    """Plot mean emergent CLI per round."""
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = {"Condition 1": "#cc4444", "Condition 2": "#cc8844", "Condition 3": "#44aa44"}

    for cond_name, runs in all_results.items():
        n_rounds = len(runs[0])
        cli_matrix = np.array([
            [round_data["emergent_cli"] for round_data in run] for run in runs
        ])
        mean = cli_matrix.mean(axis=0)
        rounds = np.arange(n_rounds)
        ax.plot(rounds, mean, label=cond_name, color=colors.get(cond_name, "gray"), linewidth=2)

    ax.axhline(y=0.89, color="black", linestyle=":", alpha=0.5, label="Baseline CLI 0.89")
    ax.set_xlabel("Simulation round")
    ax.set_ylabel("Emergent CLI")
    ax.set_title("Emergent CLI trajectory by experimental condition")
    ax.set_ylim(0, 1)
    ax.legend(loc="lower left")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def main() -> None:
    print("=" * 60)
    print("SNMS Individual Lock-in: Master Experiment Runner")
    print("=" * 60)

    all_results = {}
    summary_rows = []

    for condition in ALL_CONDITIONS:
        print(f"\nRunning {condition.description()}")
        runs = run_monte_carlo(condition, n_seeds=5)
        all_results[condition.name] = runs

        slug = condition.name.lower().replace(" ", "_")
        write_per_round_csv(condition.name, runs, DATA_DIR / f"results_{slug}.csv")

        summaries = [summarize_run(r) for r in runs]
        peak = np.mean([s["peak_adoption"] for s in summaries])
        peak_sd = np.std([s["peak_adoption"] for s in summaries])
        steady = np.mean([s["steady_state_adoption"] for s in summaries])
        steady_sd = np.std([s["steady_state_adoption"] for s in summaries])
        reversals = np.mean([s["cumulative_reversals"] for s in summaries])
        cli = np.mean([s["final_emergent_cli"] for s in summaries])

        print(f"  Peak adoption:         {peak:.3f} (SD = {peak_sd:.3f})")
        print(f"  Steady-state adoption: {steady:.3f} (SD = {steady_sd:.3f})")
        print(f"  Cumulative reversals:  {reversals:.1f}")
        print(f"  Final emergent CLI:    {cli:.3f}")

        summary_rows.append({
            "condition":               condition.name,
            "peak_adoption_mean":      round(peak, 4),
            "peak_adoption_sd":        round(peak_sd, 4),
            "steady_state_mean":       round(steady, 4),
            "steady_state_sd":         round(steady_sd, 4),
            "cumulative_reversals":    round(reversals, 1),
            "final_emergent_cli":      round(cli, 4),
        })

    write_summary_csv(summary_rows, DATA_DIR / "results_summary.csv")

    print("\nGenerating figures...")
    plot_adoption_trajectories(all_results, FIG_DIR / "fig_adoption_trajectories.png")
    plot_emergent_cli(all_results, FIG_DIR / "fig_emergent_cli.png")

    print("\nDone. Outputs:")
    print(f"  Per-round CSVs:  {DATA_DIR}/results_condition_*.csv")
    print(f"  Summary CSV:     {DATA_DIR}/results_summary.csv")
    print(f"  Figures:         {FIG_DIR}/*.png")


if __name__ == "__main__":
    main()
