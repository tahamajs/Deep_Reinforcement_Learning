# projects/ – Standalone DRL Projects

Applied standalone DRL projects live under this directory, while the canonical graduate DRL framework (`clean_grad_rl/`) lives at the repository root. Each project has its own `requirements.txt` and `README.md`.

## amasa_clean/
Applied RL project (AMASA-Complex v2: safe RL for autonomous suturing). See `projects/amasa_clean/README.md` for dataset/setup details. Install from the repository root via:
```bash
pip install -r projects/amasa_clean/requirements.txt
```
Run scripts as modules from the repository root (e.g., `python3 -m projects.amasa_clean.scripts.run_experiment --mode report_bundle`).

## ../clean_grad_rl/ (repository root)
Canonical graduate-level DRL framework (5 paper chains: value, policy, actor-critic, model-based, MARL). See `clean_grad_rl/README.md` and install via:
```bash
pip install -r clean_grad_rl/requirements.txt
```
Use `clean_grad_rl/` for experiments, suite runs, plots, and LaTeX report generation.

Add new projects under this directory with their own `README.md` and `requirements.txt` to keep isolation between environments.
