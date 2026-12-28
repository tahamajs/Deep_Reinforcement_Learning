# Workshop 4: Actor-Critic, PPO, and SAC in Discrete CartPole

Hands-on workshop implementing and comparing three policy-based deep RL algorithms—Actor-Critic (AC), Proximal Policy Optimization (PPO), and discrete Soft Actor-Critic (SAC)—from scratch in PyTorch on `CartPole-v1`.

## Files

| File | Summary |
|---|---|
| [`Workshop4_Notebook.ipynb`](Workshop4_Notebook.ipynb) | **Reinforcement Learning with Actor-Critic, PPO, and SAC in Discrete CartPole** — Covers visualization/logging helpers, Actor-Critic networks and agent, PPO with experience memory and clipped objective, discrete SAC with replay buffer and entropy regularization, training, evaluation, video generation, and TensorBoard logging. |

## Quickstart

From this directory (`Workshops/Workshop-4-Material/`):

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install jupyterlab torch gymnasium numpy matplotlib pandas imageio tensorboard
jupyter lab
```

> **Note:** Run the notebook top-to-bottom inside this directory. Generated training logs or videos should not be committed.

[← Back to Workshops](../README.md)
