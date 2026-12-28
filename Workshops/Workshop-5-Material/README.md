# Workshop 5: Model-Based RL, Planning, and Cross-Entropy Method

Three runnable notebooks covering stochastic policy optimization (CEM), model-based planning (Dyna-Q), and tree search (MCTS), accompanied by animation assets.

## Files

### Notebooks

| File | Summary |
|---|---|
| [`CEM.ipynb`](CEM.ipynb) | **Workshop 5. Cross Entropy Method** — Stochastic optimization policy search on `MountainCarContinuous`, including a vectorized parallel CEM implementation and speed-up comparison. |
| [`DynaQ.ipynb`](DynaQ.ipynb) | **Workshop 5. Model Based Reinforcement Learning** — Integrated planning, acting, and learning via Dyna-Q in a custom Dyna Maze environment built with `MiniGrid`, comparing planning steps (with `n=0` reducing to Q-learning). |
| [`MCTS.ipynb`](MCTS.ipynb) | **Workshop 5. Monte Carlo Tree Search** — Multi-agent Tic-Tac-Toe (`pettingzoo.classic.tictactoe_v3`) with random, human, and MCTS agents (selection, expansion, simulation, backpropagation). |

### Assets (`assets/`)

| File | Description |
|---|---|
| [`assets/CEM.gif`](assets/CEM.gif) | Animation related to the Cross Entropy Method notebook. |
| [`assets/TicTacToe.gif`](assets/TicTacToe.gif) | Animation related to the Tic-Tac-Toe MCTS notebook. |
| [`assets/optimal_policy.gif`](assets/optimal_policy.gif) | Optimal policy rollout animation. |
| [`assets/random_policy.gif`](assets/random_policy.gif) | Random policy rollout animation. |

## Quickstart

From this directory (`Workshops/Workshop-5-Material/`):

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install jupyterlab gymnasium torch numpy matplotlib seaborn imageio tqdm ipywidgets minigrid pettingzoo
jupyter lab
```

> **Note:** `DynaQ.ipynb` and `MCTS.ipynb` also include `!pip install` cells for `minigrid` and `pettingzoo`. Keep all asset paths relative to this folder.

Open and run the notebooks top-to-bottom.

[← Back to Workshops](../README.md)
