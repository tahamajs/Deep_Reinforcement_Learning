# Research-Grade Deep RL Framework (`clean_grad_rl/`)

A from-scratch, multi-chain Deep Reinforcement Learning framework designed for graduate research workflows under practical CPU/laptop constraints. This directory is the canonical framework root (see [`../AGENTS.md`](../AGENTS.md)).

## Algorithm Chains

Five algorithm chains share one unified runner, JSON result schema, benchmark suite, and LaTeX table pipeline:

| Chain | Algorithms | Default Config | Suite Env(s) (`fast_5chain.yaml`) | Implementation | Report Table |
|---|---|---|---|---|---|
| `value` | `dqn`, `rainbow_lite` | [`configs/chains/value.yaml`](configs/chains/value.yaml) | `CartPole-v1`, `LunarLander-v2` | [`grad_rl/algorithms/value/dqn.py`](grad_rl/algorithms/value/dqn.py) | [`report_table_dqn.tex`](report_table_dqn.tex) |
| `policy` | `reinforce`, `ppo`, `trpo_lite`, `cpo_lite` | [`configs/chains/policy.yaml`](configs/chains/policy.yaml) | `CartPole-v1`, `MountainCarContinuous-v0` | [`grad_rl/algorithms/policy/`](grad_rl/algorithms/policy/) | [`report_table_policy.tex`](report_table_policy.tex) |
| `actor_critic` | `a2c`, `sac` | [`configs/chains/actor_critic.yaml`](configs/chains/actor_critic.yaml) | `Pendulum-v1` | [`grad_rl/algorithms/actor_critic/`](grad_rl/algorithms/actor_critic/) | [`report_table_ac.tex`](report_table_ac.tex) |
| `model_based` | `dyna_q`, `mbpo_lite` | [`configs/chains/model_based.yaml`](configs/chains/model_based.yaml) | `CliffWalking-v0`, `Pendulum-v1` | [`grad_rl/algorithms/model_based/`](grad_rl/algorithms/model_based/) | [`report_table_model.tex`](report_table_model.tex) |
| `marl` | `ippo`, `qmix_lite` | [`configs/chains/marl.yaml`](configs/chains/marl.yaml) | `simple_spread_v3` | [`grad_rl/algorithms/marl/`](grad_rl/algorithms/marl/) | [`report_table_marl.tex`](report_table_marl.tex) |

Compiled bilingual reports:
- **English**: [`university_project.pdf`](university_project.pdf) (built from [`university_project.tex`](university_project.tex) + [`references.bib`](references.bib))
- **Persian**: [`report_fa.pdf`](report_fa.pdf) (built from [`report_fa.tex`](report_fa.tex))
- Additional LaTeX sources: [`report.tex`](report.tex) and [`solutions.tex`](solutions.tex)

## Project Layout

- `grad_rl/core/`: `buffers.py`, `config.py`, `logging.py`, `metrics.py`, `networks.py`, `schedulers.py`, `seeding.py`
- `grad_rl/algorithms/`: implementations grouped by chain (`value/`, `policy/`, `actor_critic/`, `model_based/`, `marl/`)
- `grad_rl/envs/`: environment adapters and `make_env` entrypoint (`grad_rl/envs/__init__.py`)
- `grad_rl/utils.py`: shared utility helpers
- `configs/chains/*.yaml`: chain and algorithm default configs
- `configs/suites/fast_5chain.yaml`: 3-seed benchmark matrix across all 5 chains (smoke & full budgets)
- `configs/`: standalone legacy configs (`value_dqn.yaml`, `policy.yaml`, `actor_critic.yaml`, `model_based.yaml`, `marl.yaml`)
- `scripts/run_experiment.py`: unified single-run entrypoint
- `scripts/run_suite.py`: benchmark matrix runner with preflight checks
- `scripts/generate_plots.py`: figures + aggregate CSV generator
- `scripts/build_report_tables.py`: LaTeX table fragment generator
- `scripts/train_*.py`: chain-specific runner scripts (`train_value.py`, `train_policy.py`, `train_actor_critic.py`, `train_model_based.py`, `train_marl.py`)
- `tests/`: 6 pytest modules (`test_bellman_and_nstep.py`, `test_buffers.py`, `test_integration_smoke.py`, `test_policy_objectives.py`, `test_qmix_monotonic.py`, `test_sac_alpha.py`)
- [`Makefile`](Makefile), [`pytest.ini`](pytest.ini), [`requirements.txt`](requirements.txt)

## Installation

Run commands below from inside `clean_grad_rl/`:

```bash
python3 -m venv .venv_runs
source .venv_runs/bin/activate
python3 -m pip install -r requirements.txt
```

## Single Experiment

```bash
PYTHONPATH=. python3 scripts/run_experiment.py \
  --chain value \
  --algo dqn \
  --env CartPole-v1 \
  --steps 20000 \
  --seed 0
```

Default output path pattern:

```text
outputs/runs/<chain>/<algo>/<env>/seed_<n>/metrics.json
```

Optional flags: `--config`, `--out-dir`, `--episodes` (for episodic tasks such as `dyna_q`).

## Suite Execution

Smoke mode:

```bash
PYTHONPATH=. python3 scripts/run_suite.py \
  --suite configs/suites/fast_5chain.yaml \
  --mode smoke
```

Full mode (3 seeds: `0, 1, 2`):

```bash
PYTHONPATH=. python3 scripts/run_suite.py \
  --suite configs/suites/fast_5chain.yaml \
  --mode full
```

`scripts/run_suite.py` runs environment preflight checks and marks unavailable environments as `skipped` in the suite manifest. Additional flags: `--out-root`, `--max-runs`, `--timeout-sec`.

## Analytics & Report Sync

```bash
mkdir -p /tmp/mplconfig
MPLBACKEND=Agg MPLCONFIGDIR=/tmp/mplconfig PYTHONPATH=. python3 scripts/generate_plots.py \
  --suite-dir outputs/suite_reports \
  --runs-root outputs/runs

python3 scripts/build_report_tables.py \
  --aggregate-csv outputs/suite_reports/tables/aggregate_metrics.csv \
  --out-root .
```

Or via [`Makefile`](Makefile):

```bash
make analytics
```

Generated artifacts (written to git-ignored `outputs/` except table fragments):
- Figures: `outputs/suite_reports/figures/*.png`
- Aggregate CSV: `outputs/suite_reports/tables/aggregate_metrics.csv`
- Table fragments: `report_table_{dqn,policy,ac,model,marl}.tex`

## Compile Reports

English ([`university_project.pdf`](university_project.pdf)):

```bash
latexmk -pdf university_project.tex
```

Persian ([`report_fa.pdf`](report_fa.pdf)):

```bash
latexmk -xelatex report_fa.tex
```

Or build both with `make pdf`, and remove LaTeX build artifacts with `make clean` (never commit `*.aux`, `*.bbl`, `*.fls`, `*.xdv`, etc.).

## Tests

Fast unit tests:

```bash
PYTHONPATH=. python3 -m pytest tests -k "not slow"
```

Slow integration smoke test (marker defined in [`pytest.ini`](pytest.ini)):

```bash
PYTHONPATH=. python3 -m pytest tests/test_integration_smoke.py -m slow
```

## Notes

- `clean_grad_rl/` is the canonical framework root (see [`../AGENTS.md`](../AGENTS.md) for directory naming rules).
- Tracking is local-only (JSON/CSV/PNG under git-ignored `outputs/`).
- Headline comparisons should use 3 seeds (`0, 1, 2`) via `configs/suites/fast_5chain.yaml`.
