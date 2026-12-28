"""Visualization helpers for VAD-PPO experiments.

Run examples:
  python scripts/visualize_vadppo.py logs/vadppo_log.csv pictures/gamma.png
  python scripts/visualize_vadppo.py logs/vadppo_log.csv pictures/returns.png --which returns
"""
from typing import Optional

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def ensure_out_dir(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)


def plot_gamma_and_var(df: pd.DataFrame, out: str) -> None:
    ensure_out_dir(out)
    plt.figure(figsize=(8, 3))
    plt.plot(df["update"], df["gamma"], label="gamma")
    if "varA" in df.columns:
        plt.plot(df["update"], df["varA"], label="varA")
    plt.xlabel("update")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out, dpi=300)


def plot_returns(df: pd.DataFrame, out: str) -> None:
    ensure_out_dir(out)
    plt.figure(figsize=(8, 4))
    plt.plot(df["update"], df["return_mean"], label="return_mean")
    if "return_std" in df.columns:
        plt.fill_between(
            df["update"],
            df["return_mean"] - df["return_std"],
            df["return_mean"] + df["return_std"],
            alpha=0.2,
        )
    plt.xlabel("update")
    plt.ylabel("return")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out, dpi=300)


def plot_adv_hist(adv_arr: np.ndarray, out: str, bins: int = 80) -> None:
    ensure_out_dir(out)
    plt.figure(figsize=(6, 4))
    plt.hist(adv_arr.flatten(), bins=bins, density=True)
    plt.xlabel("advantage")
    plt.ylabel("density")
    plt.tight_layout()
    plt.savefig(out, dpi=300)


def main():
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("csv")
    p.add_argument("out")
    p.add_argument("--which", choices=["gamma", "returns"], default="gamma")
    p.add_argument("--adv-file", type=str, default="")
    args = p.parse_args()

    df = pd.read_csv(args.csv)
    if args.which == "gamma":
        plot_gamma_and_var(df, args.out)
    else:
        plot_returns(df, args.out)

    if args.adv_file:
        try:
            npz = np.load(args.adv_file)
            if "adv" in npz:
                plot_adv_hist(npz["adv"], args.out.replace(".png", "_adv.png"))
        except Exception:
            print("No advantage array found in adv file or failed to load")


if __name__ == "__main__":
    main()
