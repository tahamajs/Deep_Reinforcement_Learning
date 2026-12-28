"""Demo: use a small neural network as model for PUCT MCTS.
"""
from typing import Tuple
import argparse
import torch
import random
import numpy as np

from src.mcts.nn_model import SmallDiscreteModel
from src.mcts.puct import PUCT


def run_nn_demo(seed: int = 0, sims: int = 100):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    model = SmallDiscreteModel(n_actions=3, hidden=64)
    # optionally do a tiny supervised fit to mimic heuristic (distance to goal)
    # We'll train on states -5..5 to predict priors that favor moving right when goal positive
    states = torch.arange(-5, 6, dtype=torch.float32).unsqueeze(-1)
    goal = 3.0
    def heuristic_priors(s):
        d = goal - float(s)
        scores = torch.tensor([-(abs(d - a)) for a in [-1, 0, 1]], dtype=torch.float32)
        return torch.softmax(scores, dim=0)

    optimizer = torch.optim.Adam(model.parameters(), lr=1e-2)
    for _ in range(200):
        idx = torch.randint(0, states.shape[0], (16,))
        batch = states[idx]
        logits, vals = model(batch)
        # policy loss: KL to heuristic priors
        target = torch.stack([heuristic_priors(s.item()) for s in batch.squeeze(-1)], dim=0)
        loss_p = torch.nn.functional.kl_div(torch.log_softmax(logits, dim=-1), target, reduction='batchmean')
        # value loss: negative distance
        target_v = -torch.abs(goal - batch.squeeze(-1))
        loss_v = torch.nn.functional.mse_loss(vals, target_v)
        loss = loss_p + 0.1 * loss_v
        optimizer.zero_grad(); loss.backward(); optimizer.step()

    # run PUCT
    action_space = [0, 1, 2]
    puct = PUCT(model, action_space=action_space, c_puct=1.0, dirichlet_alpha=0.3)
    root_state = 0
    root = puct.search(root_state, num_simulations=sims)

    visits = {a: child.visits for a, child in root.children.items()}
    best = max(visits.items(), key=lambda kv: kv[1])[0]
    print(f"Seed {seed} best action idx {best} visits {visits}")
    return root, best


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--seed', type=int, default=0)
    parser.add_argument('--sims', type=int, default=100)
    args = parser.parse_args()
    run_nn_demo(seed=args.seed, sims=args.sims)
