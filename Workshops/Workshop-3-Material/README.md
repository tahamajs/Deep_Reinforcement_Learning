# Workshop 3: REINFORCE & Genetic Algorithms

Hands-on policy gradient workshop implementing the REINFORCE algorithm in `CartPole-v1` and comparing REINFORCE against a Genetic Algorithm (GA) in a custom GridWorld environment.

## Files

| File | Summary |
|---|---|
| [`Workshop3_Notebook.ipynb`](Workshop3_Notebook.ipynb) | **Implementation REINFORCE Algorithm in CartPole-v1 & REINFORCE vs Genetic Algorithm** — Policy network definition, training loop, reward plots, and rollout simulation on `CartPole-v1`, followed by a custom GridWorld environment comparing REINFORCE against a Genetic Algorithm. |

## Quickstart

From this directory (`Workshops/Workshop-3-Material/`):

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install jupyterlab torch gym numpy matplotlib imageio
jupyter lab
```

> **Note:** This notebook imports legacy `gym` (and `imageio` for simulation videos). Run top-to-bottom inside this directory.

[← Back to Workshops](../README.md)
