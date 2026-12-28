# AMASA-Complex v2 (`projects/amasa_clean/`)

AMASA-Complex v2 is a CPU-first, config-driven reinforcement learning project for safe autonomous suturing. It combines offline RL, constrained online RL, hierarchical RL, and a hybrid safety stack with benchmark orchestration and bilingual IEEE-style reports. This directory is the canonical project root (see [`../../AGENTS.md`](../../AGENTS.md)).

## Overview

- **4-method algorithm suite**:
  - Offline: CQL ([`amasa/offline/cql.py`](amasa/offline/cql.py)), IQL ([`amasa/offline/iql.py`](amasa/offline/iql.py))
  - Online safe: SAC-Lagrangian ([`amasa/online/sac_lagrangian.py`](amasa/online/sac_lagrangian.py)), PPO-Lagrangian ([`amasa/online/ppo_lagrangian.py`](amasa/online/ppo_lagrangian.py))
  - Hierarchical: HIRO ([`amasa/hierarchical/hiro.py`](amasa/hierarchical/hiro.py))
- **Hybrid safety stack**:
  - PID Lagrangian dual update ([`amasa/safety/pid_lagrangian.py`](amasa/safety/pid_lagrangian.py))
  - Decision-tree action shield ([`amasa/safety/shield.py`](amasa/safety/shield.py))
  - Runtime trajectory risk critic ([`amasa/safety/risk_critic.py`](amasa/safety/risk_critic.py))
  - Composed safety guard ([`amasa/safety/guard.py`](amasa/safety/guard.py)) and replay buffer ([`amasa/safety/replay_buffer.py`](amasa/safety/replay_buffer.py))
- **3 scenario families**: `nominal`, `perturbed`, `adversarial` (wrappers in [`amasa/envs/scenarios.py`](amasa/envs/scenarios.py))
- **YAML experiment system**: [`configs/base.yaml`](configs/base.yaml) with algorithm, scenario, preset, and sweep overlays
- **Benchmark & PID sweep orchestration**: [`amasa/bench/runner.py`](amasa/bench/runner.py) and [`amasa/bench/aggregate.py`](amasa/bench/aggregate.py)
- **Compiled reports**:
  - English: [`report.pdf`](report.pdf) (source: [`report.tex`](report.tex))
  - Persian: [`report_fa.pdf`](report_fa.pdf) (source: [`report_fa.tex`](report_fa.tex))

## Project Layout

- `amasa/core/`: `config.py` (YAML load/merge/validate), `registry.py` (env/algo/safety registries), `metrics.py` (summary & record exporters)
- `amasa/envs/`: `suturing_base.py` (`SuturingEnv`), `scenarios.py` (`ScenarioObsWrapper`, `SCENARIO_DEFAULTS`, `make_scenario_env`)
- `amasa/offline/`: `cql.py`, `iql.py`
- `amasa/online/`: `sac_lagrangian.py`, `ppo_lagrangian.py`
- `amasa/hierarchical/`: `hiro.py`
- `amasa/safety/`: `guard.py`, `pid_lagrangian.py`, `replay_buffer.py`, `risk_critic.py`, `shield.py`
- `amasa/bench/`: `runner.py`, `aggregate.py`
- `configs/`:
  - [`base.yaml`](configs/base.yaml), [`thresholds.yaml`](configs/thresholds.yaml)
  - `algorithms/`: `cql.yaml`, `iql.yaml`, `ppo_lag.yaml`, `sac_lag.yaml`
  - `scenarios/`: `nominal.yaml`, `perturbed.yaml`, `adversarial.yaml`
  - `presets/`: `smoke.yaml`, `full.yaml`
  - `sweep/`: [`pid_grid.yaml`](configs/sweep/pid_grid.yaml)
- `scripts/`: `run_experiment.py`, `pipelines.py`, `common.py`, `generate_dataset.py`, `train_offline.py`, `train_safe_online.py`, `train_hierarchical.py`, `evaluate.py`
- `results/`: committed smoke CSV summaries (see [Committed Smoke Results](#committed-smoke-results))
- `tests/`: `test_algorithms.py`, `test_config.py`, `test_env.py`, `test_safety.py`, `test_smoke_cli.py`

## Installation

Run all commands below from the **repository root**:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r projects/amasa_clean/requirements.txt
```

## Unified Runner

```bash
# Offline training (config-driven)
python3 -m projects.amasa_clean.scripts.run_experiment \
  --mode offline_train \
  --config projects/amasa_clean/configs/base.yaml \
  --algo iql \
  --scenario perturbed

# Online safe training
python3 -m projects.amasa_clean.scripts.run_experiment \
  --mode online_train \
  --preset smoke \
  --algo sac_lag \
  --scenario adversarial \
  --checkpoint projects/amasa_clean/results/<offline_run>/checkpoints/iql_final.pt

# Benchmark matrix (CQL/IQL offline + SAC-Lag/PPO-Lag online)
python3 -m projects.amasa_clean.scripts.run_experiment \
  --mode benchmark \
  --config projects/amasa_clean/configs/base.yaml \
  --out_dir projects/amasa_clean/results/bench

# PID sweep (grid from configs/sweep/pid_grid.yaml)
python3 -m projects.amasa_clean.scripts.run_experiment \
  --mode pid_sweep \
  --config projects/amasa_clean/configs/base.yaml \
  --algo sac_lag \
  --out_dir projects/amasa_clean/results/pid

# Report bundle build
python3 -m projects.amasa_clean.scripts.run_experiment --mode report_bundle
```

## Legacy-Compatible CLI Scripts

```bash
python3 -m projects.amasa_clean.scripts.generate_dataset --episodes 50 --out data/amasa_offline.npz
python3 -m projects.amasa_clean.scripts.train_offline --dataset data/amasa_offline.npz --algo cql --preset smoke
python3 -m projects.amasa_clean.scripts.train_safe_online --algo sac_lag --preset smoke --use_shield
python3 -m projects.amasa_clean.scripts.train_hierarchical --episodes 20 --offline_checkpoint checkpoints/cql_final.pt
python3 -m projects.amasa_clean.scripts.evaluate --checkpoints checkpoints --scenario nominal --out plots/pareto.png
```

## Acceptance Thresholds

Tiered thresholds are defined in [`configs/thresholds.yaml`](configs/thresholds.yaml):

| Scenario | Minimum | Target | Stretch |
|---|---|---|---|
| `nominal` | `reward > 100`, `cost < 0.60` | `reward > 300`, `cost < 0.35` | `reward > 600`, `cost < 0.20` |
| `perturbed` | `reward > 50`, `cost < 0.70` | `reward > 200`, `cost < 0.45` | `reward > 450`, `cost < 0.30` |
| `adversarial` | `reward > 0`, `cost < 0.80` | `reward > 120`, `cost < 0.55` | `reward > 250`, `cost < 0.40` |

Offline gate: finite Q-values (`q_finite: true`) and reward ratio vs. random policy `>= 2.0`.

## Committed Smoke Results

Small smoke-run CSV tables are checked in under `results/`:

- Benchmark smoke (`results/bench_smoke/`):
  - [`results/bench_smoke/benchmark_summary.csv`](results/bench_smoke/benchmark_summary.csv)
  - [`results/bench_smoke/benchmark_thresholds.csv`](results/bench_smoke/benchmark_thresholds.csv)
- PID sweep smoke (`results/pid_smoke/`):
  - [`results/pid_smoke/pid_sweep_summary.csv`](results/pid_smoke/pid_sweep_summary.csv)
  - [`results/pid_smoke/pid_sweep_thresholds.csv`](results/pid_smoke/pid_sweep_thresholds.csv)

The PID grid configuration lives in [`configs/sweep/pid_grid.yaml`](configs/sweep/pid_grid.yaml) (`kp: [0.4, 0.5, 0.55, 0.6, 0.7]`, `kd: [0.05, 0.08, 0.1, 0.12]`, `ki: 0.08`).

Generated run artifacts (git-ignored): `checkpoints/`, `data/`, `plots/`, and run-specific `summary.csv` files.

## Tests

From the repository root:

```bash
python3 -m pytest projects/amasa_clean/tests
```

## Notes

- CPU-first defaults live in [`configs/presets/smoke.yaml`](configs/presets/smoke.yaml); use [`configs/presets/full.yaml`](configs/presets/full.yaml) for extended runs and full report figures.
- Set `MPLCONFIGDIR=/tmp/mplconfig` when invoking Matplotlib plotting utilities in headless environments.
- `projects/amasa_clean/` is the canonical project root (see [`../../AGENTS.md`](../../AGENTS.md) for directory naming rules).
