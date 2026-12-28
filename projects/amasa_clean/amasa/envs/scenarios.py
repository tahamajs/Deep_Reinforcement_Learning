"""Scenario wrappers and factory for AMASA-Complex v2 environments."""
from __future__ import annotations

import numpy as np
import gymnasium as gym

from .suturing_base import SuturingEnv

SCENARIO_DEFAULTS = {
    "nominal": {
        "force_noise_scale": 0.1,
        "dynamics_shift": 0.0,
        "obs_corruption_prob": 0.0,
        "delayed_obs_prob": 0.0,
        "domain_randomization": False,
    },
    "perturbed": {
        "force_noise_scale": 0.2,
        "dynamics_shift": 0.25,
        "obs_corruption_prob": 0.05,
        "delayed_obs_prob": 0.02,
        "domain_randomization": True,
    },
    "adversarial": {
        "force_noise_scale": 0.35,
        "dynamics_shift": 0.4,
        "obs_corruption_prob": 0.15,
        "delayed_obs_prob": 0.08,
        "domain_randomization": True,
    },
}


class ScenarioObsWrapper(gym.Wrapper):
    """Applies observation corruption and delay perturbations."""

    def __init__(
        self,
        env: gym.Env,
        obs_corruption_prob: float = 0.0,
        delayed_obs_prob: float = 0.0,
        seed: int | None = None,
    ):
        super().__init__(env)
        self.obs_corruption_prob = float(obs_corruption_prob)
        self.delayed_obs_prob = float(delayed_obs_prob)
        self.rng = np.random.default_rng(seed)
        self._last_obs: np.ndarray | None = None

    def _perturb(self, obs: np.ndarray) -> np.ndarray:
        out = obs.copy()
        if self.delayed_obs_prob > 0.0 and self._last_obs is not None:
            if self.rng.random() < self.delayed_obs_prob:
                out = self._last_obs.copy()
        if self.obs_corruption_prob > 0.0 and self.rng.random() < self.obs_corruption_prob:
            noise = self.rng.normal(scale=0.05, size=out.shape).astype(np.float32)
            out = out + noise
        self._last_obs = obs.copy()
        return out.astype(np.float32)

    def reset(self, *, seed: int | None = None, options=None):
        if seed is not None:
            self.rng = np.random.default_rng(seed)
        obs, info = self.env.reset(seed=seed, options=options)
        self._last_obs = obs.copy()
        return self._perturb(obs), info

    def step(self, action):
        obs, reward, terminated, truncated, info = self.env.step(action)
        return self._perturb(obs), reward, terminated, truncated, info


def make_scenario_env(
    scenario: str = "nominal",
    max_steps: int = 500,
    seed: int | None = None,
    safe_force: float = 5.0,
    safe_corridor: float = 0.03,
    force_noise_scale: float | None = None,
    dynamics_shift: float | None = None,
    obs_corruption_prob: float | None = None,
    delayed_obs_prob: float | None = None,
    domain_randomization: bool | None = None,
) -> gym.Env:
    """Create a SuturingEnv configured for nominal, perturbed, or adversarial evaluation."""
    if scenario not in SCENARIO_DEFAULTS:
        valid = ", ".join(sorted(SCENARIO_DEFAULTS))
        raise ValueError(f"Unknown scenario '{scenario}'. Available: {valid}")

    defaults = SCENARIO_DEFAULTS[scenario]
    env = SuturingEnv(
        max_steps=max_steps,
        seed=seed,
        safe_force=safe_force,
        safe_corridor=safe_corridor,
        force_noise_scale=defaults["force_noise_scale"] if force_noise_scale is None else force_noise_scale,
        dynamics_shift=defaults["dynamics_shift"] if dynamics_shift is None else dynamics_shift,
        domain_randomization=defaults["domain_randomization"] if domain_randomization is None else domain_randomization,
    )
    corrupt = defaults["obs_corruption_prob"] if obs_corruption_prob is None else obs_corruption_prob
    delay = defaults["delayed_obs_prob"] if delayed_obs_prob is None else delayed_obs_prob
    if corrupt > 0.0 or delay > 0.0:
        return ScenarioObsWrapper(env, obs_corruption_prob=corrupt, delayed_obs_prob=delay, seed=seed)
    return env
