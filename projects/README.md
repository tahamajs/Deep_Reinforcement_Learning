# projects/ – Standalone DRL Projects

Applied standalone DRL projects live under this directory, while the canonical graduate DRL framework ([`../clean_grad_rl/`](../clean_grad_rl/)) lives at the repository root. Each project keeps its own `README.md`, `requirements.txt`, configs, and test suite for isolated environments.

## Overview

| Project | Path | Focus | Requirements | Reports |
|---|---|---|---|---|
| **AMASA-Complex v2** | [`amasa_clean/`](amasa_clean/) | CPU-first safe, offline, and hierarchical RL for autonomous suturing (CQL, IQL, SAC-Lag, PPO-Lag + hybrid safety stack) | [`amasa_clean/requirements.txt`](amasa_clean/requirements.txt) | [`report.pdf`](amasa_clean/report.pdf), [`report_fa.pdf`](amasa_clean/report_fa.pdf) |
| **Graduate DRL Framework** | [`../clean_grad_rl/`](../clean_grad_rl/) | Canonical 5-chain research DRL framework (`value`, `policy`, `actor_critic`, `model_based`, `marl`) with suite runner and LaTeX tables | [`../clean_grad_rl/requirements.txt`](../clean_grad_rl/requirements.txt) | [`university_project.pdf`](../clean_grad_rl/university_project.pdf), [`report_fa.pdf`](../clean_grad_rl/report_fa.pdf) |

## Setup & Tests

Run all commands from the **repository root** using `python3`.

### AMASA-Complex v2 (`projects/amasa_clean/`)

```bash
python3 -m venv .venv-amasa && source .venv-amasa/bin/activate
python3 -m pip install -r projects/amasa_clean/requirements.txt

# Run unit & CLI smoke tests
python3 -m pytest projects/amasa_clean/tests

# Run unified experiment runner (e.g., report bundle or benchmark)
python3 -m projects.amasa_clean.scripts.run_experiment --mode report_bundle
```

See [`amasa_clean/README.md`](amasa_clean/README.md) for configs, safety thresholds, committed smoke results, and legacy CLI scripts.

### Graduate DRL Framework (`clean_grad_rl/`)

```bash
python3 -m venv .venv-grad-rl && source .venv-grad-rl/bin/activate
python3 -m pip install -r clean_grad_rl/requirements.txt

# Run fast unit tests
PYTHONPATH=clean_grad_rl python3 -m pytest -c clean_grad_rl/pytest.ini clean_grad_rl/tests -k "not slow"
```

See [`../clean_grad_rl/README.md`](../clean_grad_rl/README.md) for single runs, 5-chain suite execution, plot/table generation, and LaTeX compilation.

## Adding New Projects

Place new standalone projects under `projects/<project_name>/` with their own `README.md`, `requirements.txt`, and `tests/`. Do not create duplicate or versioned twin directories (see [`../AGENTS.md`](../AGENTS.md)).
