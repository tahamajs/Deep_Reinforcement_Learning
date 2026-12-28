# Workshop 1: Introduction to Reinforcement Learning & Pygame

Hands-on introductory session covering core RL concepts, Gymnasium environments, wrappers, Stable-Baselines3, TensorBoard logging, and building simple Pygame environments.

## Files

| File | Summary |
|---|---|
| [`Workshop1_Notebook.ipynb`](Workshop1_Notebook.ipynb) | **Workshop 1. Introduction to Reinforcement Learning** — MDP components, creating environments from scratch, Gymnasium action/observation/reward spaces, custom `gymnasium` environments and wrappers, Stable-Baselines3 (A2C, DQN, PPO, SAC), TensorBoard monitoring, and a brief Pygame introduction. |
| [`Workshop1_PyGame.ipynb`](Workshop1_PyGame.ipynb) | **Python Pygame Tutorial For HW01 Bonus Task** — Game loop, events, display screens, colors, `Rect` collision detection, sprites, and wrapping a Pygame sprite game as a Gymnasium environment. |

## Quickstart

From this directory (`Workshops/Workshop-1-Material/`):

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install jupyterlab gymnasium[all] stable-baselines3 pygame numpy matplotlib pandas tensorboard
jupyter lab
```

> **Note:** On headless servers, Pygame display examples may require a virtual display (e.g., `pyvirtualdisplay` / `xvfb`) or running locally. Some notebooks include optional `!pip install` cells (such as `swig` or `pyglet`); install only what your environment needs.

Open and run the notebooks top-to-bottom. Keep any relative paths relative to this folder.

[← Back to Workshops](../README.md)
