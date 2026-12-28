# Workshop 2: Solving Finite MDPs & Deep Q-Learning

Four-part hands-on series progressing from tabular Dynamic Programming, Monte Carlo, and Temporal-Difference methods on `FrozenLake` to Deep Q-Learning (DQN) on `LunarLander`.

## Files

| File | Summary |
|---|---|
| [`1-solving-mdp-using-dynamic-programming.ipynb`](1-solving-mdp-using-dynamic-programming.ipynb) | **Part 1: Dynamic Programming** — Finite MDP review, `FrozenLake` setup, Bellman expectation/optimality equations, policy evaluation, policy iteration, and value iteration. |
| [`2-solving-mdp-using-monte-carlo-methods.ipynb`](2-solving-mdp-using-monte-carlo-methods.ipynb) | **Part 2: Monte Carlo Methods** — Return estimation, state/action-value prediction, on-policy MC control, and off-policy MC prediction/control with ordinary and weighted importance sampling. |
| [`3-solving-mdp-using-td-learning.ipynb`](3-solving-mdp-using-td-learning.ipynb) | **Part 3: TD-learning** — Temporal-difference prediction (`TD(0)`), on-policy TD control (`SARSA`), and off-policy TD control (`Q-learning`) on `FrozenLake`. |
| [`4-dqn-on-lunar-lander.ipynb`](4-dqn-on-lunar-lander.ipynb) | **Deep Q-Learning on Lunar Lander** — Environment overview (`Discrete(4)` actions), PyTorch Deep Q-Network, replay buffer, DQN agent, and training loop. |

## Quickstart

From this directory (`Workshops/Workshop-2-Material/`):

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install jupyterlab "gymnasium[toy_text]" numpy matplotlib pandas seaborn torch
jupyter lab
```

> **Note:** Notebook 4 (`4-dqn-on-lunar-lander.ipynb`) uses legacy `gym` with `box2d` (`swig` and `gym[box2d]`). If you run it in a modern environment, install `swig` and `gym[box2d]` (or adapt imports to `gymnasium`).

Open and run the notebooks in numerical order (1 → 4). Keep any relative paths relative to this folder.

[← Back to Workshops](../README.md)
