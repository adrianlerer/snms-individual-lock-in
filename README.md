# SNMS Individual Lock-in: Demonstration Repository

This repository accompanies the paper:

> Lerer, I. A. (2026). *From Macro Rigidity to Micro Lock-in: Individual Trajectory Accumulation, Self-Referential Normativity, and Synthetic Populations as Pre-Promulgation Test Beds for Legal Reform.* Zenodo. DOI: forthcoming.

## Purpose

This repository contains demonstration code that reproduces the qualitative results reported in Section 8 of the paper. The code simulates an 816-agent population calibrated to a high-CLI regulatory regime (Argentina, CLI 0.89) and tests three reform protocols against the framework's central prediction: protocols implementing fewer than five simultaneous conditions are absorbed by the existing equilibrium; the five-condition simultaneous protocol produces sustained equilibrium displacement.

## Scope and limitations

This code is **demonstration code**. It is not the canonical SNMS engine.

- The canonical SNMS framework is documented in Lerer (2026), available at https://doi.org/10.5281/zenodo.19010941 and in the replication repository at https://github.com/adrianlerer/816-agentes-institucionales-argentinos-EPT.
- The code in this repository implements a reduced-form model that reproduces the qualitative dynamics reported in the paper. Internal calibrations of the canonical SNMS engine are not exposed.
- Researchers seeking to extend the framework should consult the canonical SNMS publication and contact the author for access to internal calibration parameters where appropriate.

## What this code does

1. Instantiates an 816-agent population across seven types (Constitutional Court justices, governing-coalition legislators, opposition legislators, labor confederations, regulated firms, citizens, regulator).
2. Assigns each agent two parameters specific to this paper: an individual lock-in score (`lambda`) calibrated by agent type, and a behavioral transfer coefficient (`tau`) calibrated to interaction history.
3. Runs three experimental conditions corresponding to the three reform protocols defined in the paper.
4. Reports four outcome measures across 100 simulation rounds with five Monte Carlo seeds: adoption rate, reversal frequency, emergent CLI, and equilibrium stability.
5. Performs sensitivity analysis on key parameters.

## Replication

```bash
git clone https://github.com/adrianlerer/snms-individual-lock-in.git
cd snms-individual-lock-in
pip install -r requirements.txt
python experiments/run_all.py
```

Expected runtime: approximately 90 seconds on standard hardware. Results are written to `data/results.csv` and figures are written to `figures/`.

The output should reproduce the qualitative pattern reported in Section 8.5 of the paper. Exact numerical values may differ slightly from the paper due to differences in the demonstration model from the canonical SNMS engine; the qualitative ranking of conditions (Condition 1 < Condition 2 < Condition 3) is robust.

## Repository structure

```
snms-individual-lock-in/
├── README.md                  This file
├── LICENSE                    AGPL-3.0
├── requirements.txt           Python dependencies
├── src/
│   ├── __init__.py
│   ├── agents.py              Agent classes and population construction
│   ├── lockin.py              Individual lock-in parameter
│   ├── transfer.py            Behavioral transfer mechanism
│   ├── conditions.py          Three experimental conditions
│   ├── metrics.py             Outcome measures
│   └── simulation.py          Simulation loop
├── experiments/
│   ├── condition_1.py         Normative redesign only
│   ├── condition_2.py         Normative redesign + transition engineering
│   ├── condition_3.py         Five-condition simultaneous protocol
│   ├── sensitivity.py         Parameter sensitivity analysis
│   └── run_all.py             Master runner for all experiments
├── data/
│   └── calibration.json       Population calibration constants (public)
├── docs/
│   ├── experimental_protocol.md   Detailed experimental specification
│   ├── parameter_calibration.md   Calibration rationale
│   └── interpreting_results.md    How to read the output
├── notebooks/
│   └── analysis.ipynb         Post-hoc analysis and figure generation
└── figures/                   Output figures (generated)
```

## Citation

If you use this code in academic work, please cite both the paper and this repository:

**Paper:**
> Lerer, I. A. (2026). From Macro Rigidity to Micro Lock-in: Individual Trajectory Accumulation, Self-Referential Normativity, and Synthetic Populations as Pre-Promulgation Test Beds for Legal Reform. Zenodo.

**Repository:**
> Lerer, I. A. (2026). snms-individual-lock-in: Demonstration code for the individual lock-in experimental protocol. GitHub. https://github.com/adrianlerer/snms-individual-lock-in

## Related work

- **Canonical SNMS engine:** https://github.com/adrianlerer/816-agentes-institucionales-argentinos-EPT
- **Paper Z10 (Simulating Institutional Dynamics):** https://doi.org/10.5281/zenodo.19010941
- **Paper Z12 (CGT Injunction and CLI):** https://doi.org/10.5281/zenodo.19340088
- **Behavioral transfer in AI agents (Luo et al. 2026):** arXiv:2604.19925

## License

Code: AGPL-3.0 (see LICENSE file).

The paper itself is licensed under CC BY 4.0 via Zenodo. The reduced-form model implemented in this repository does not expose proprietary calibrations of the canonical SNMS engine.

## Contact

Ignacio Adrián Lerer
Independent Researcher, Buenos Aires, Argentina
adrian@lerer.com.ar
ORCID: 0009-0007-6378-9749

## Author's note on AI use

AI tools were used for code drafting, documentation review, and result formatting. The framework, experimental design, theoretical claims, and conclusions are the author's original contribution.
