"""Environment factory utilities for clean_grad_rl."""
from __future__ import annotations

import gymnasium as gym

from grad_rl.core.seeding import seed_env


def make_env(env_id: str, seed: int | None = None, **kwargs) -> gym.Env:
    """Create and optionally seed a single Gymnasium environment."""
    env = gym.make(env_id, **kwargs)
    if seed is not None:
        seed_env(env, seed)
    return env


__all__ = ["make_env"]
