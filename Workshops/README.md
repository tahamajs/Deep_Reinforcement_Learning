# Workshops – Hands-On Sessions

Six workshop folders containing runnable Jupyter notebooks (12 notebooks total and 4 GIF assets in Workshop 5).

## Sessions

| Workshop | README | Topics | Notebooks | Extra Assets |
|---|---|---|---:|---:|
| [`Workshop-1-Material/`](Workshop-1-Material/) | [`README.md`](Workshop-1-Material/README.md) | Intro to RL, Gymnasium, wrappers, SB3, TensorBoard, and Pygame | 2 | 0 |
| [`Workshop-2-Material/`](Workshop-2-Material/) | [`README.md`](Workshop-2-Material/README.md) | Tabular DP, Monte Carlo, TD learning (`FrozenLake`), and DQN (`LunarLander`) | 4 | 0 |
| [`Workshop-3-Material/`](Workshop-3-Material/) | [`README.md`](Workshop-3-Material/README.md) | REINFORCE on `CartPole-v1` and REINFORCE vs. Genetic Algorithm on GridWorld | 1 | 0 |
| [`Workshop-4-Material/`](Workshop-4-Material/) | [`README.md`](Workshop-4-Material/README.md) | Actor-Critic, PPO, and discrete SAC on `CartPole-v1` | 1 | 0 |
| [`Workshop-5-Material/`](Workshop-5-Material/) | [`README.md`](Workshop-5-Material/README.md) | Cross Entropy Method (`CEM`), model-based `Dyna-Q`, and `MCTS` | 3 | 4 (`assets/*.gif`) |
| [`Workshop-6-Material/`](Workshop-6-Material/) | [`README.md`](Workshop-6-Material/README.md) | Multi-armed & contextual bandits, exploration strategies, and applications | 1 | 0 |

## How to Run

1. Choose a workshop folder and follow the package list in its `README.md` (creating a `python3` virtual environment is recommended):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Keep any asset or relative paths relative to the workshop directory (for example, `Workshop-5-Material/assets/`).
3. Launch `jupyter lab` inside the chosen workshop directory and run the notebooks top-to-bottom.
