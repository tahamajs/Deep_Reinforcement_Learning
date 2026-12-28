"""Minimal LightZero-like integration demo using the MuZeroAdapter + PUCT.

This script demonstrates a simple planning loop:
 - wrap a model with MuZeroAdapter
 - run PUCT to choose an action from the root
 - apply the action to a simple deterministic environment (1D position)
 - repeat for a small horizon

The goal is to show the mapping between a MuZero-style adapter and MCTS search.
"""
from typing import Any
import argparse
import random
import numpy as np
import torch

from src.mcts.puct import PUCT
from src.mcts.nn_model import SmallDiscreteModel
from src.crosshq.mcts_adapter import CrossHQMCTSAdapter
from paperAssignments.Assignments1_50.CA5.integrations.lightzero_adapter import MuZeroAdapter  # noqa: E402


class SimpleEnv:
    def __init__(self, goal: int = 3):
        self.goal = goal
        self.state = 0

    def step(self, action_idx: int):
        # map idx 0->-1,1->0,2->+1
        delta = action_idx - 1
        self.state += delta
        reward = 1.0 if self.state == self.goal else 0.0
        done = self.state == self.goal
        return self.state, reward, done


def run_planning(seed: int = 0, sims: int = 50, horizon: int = 5):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    # small learned model
    model = SmallDiscreteModel(n_actions=3, hidden=64)
    adapter = MuZeroAdapter(model)

    action_space = [0, 1, 2]
    puct = PUCT(adapter, action_space=action_space, c_puct=1.0, dirichlet_alpha=0.3)

    env = SimpleEnv(goal=3)

    for t in range(horizon):
        root = puct.search(env.state, num_simulations=sims)
        # pick best by visits
        best_idx = max(root.children.items(), key=lambda kv: kv[1].visits)[0]
        state, reward, done = env.step(best_idx)
        print(f"t={t} chosen={best_idx} state={state} reward={reward} done={done}")
        if done:
            break


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--sims", type=int, default=50)
    parser.add_argument("--horizon", type=int, default=5)
    args = parser.parse_args()
    run_planning(seed=args.seed, sims=args.sims, horizon=args.horizon)
