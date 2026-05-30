from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


LABELS = {
    "adult_mi_x_seed": "Adult 9-world",
    "adult_imputation_only": "Adult imputation-only",
    "adult_m5_seed3_fixed_pool": "Adult 15-world",
    "diabetes_mi_x_seed_mlp": "Diabetes MLP",
    "diabetes_mi_x_seed_logistic": "Diabetes logistic",
}


def quota_figure(root: Path) -> None:
    table = pd.read_csv(root / "artifacts/tables/table_VI_frequency_quota_all.csv")
    fig, ax = plt.subplots(figsize=(6.6, 3.8), dpi=180)
    for run, group in table.groupby("run", sort=False):
        group = group.sort_values("quota")
        ax.plot(group["quota"] / group["n_worlds"], group["n_accept"], marker="o", label=LABELS.get(run, run))
    ax.set_xlabel("Required passing-world fraction")
    ax.set_ylabel("Accepted candidates")
    ax.set_title("Frequency quota tradeoff")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=7, ncol=2)
    fig.tight_layout()
    fig.savefig(root / "artifacts/figures/figure_3_frequency_quota.png")
    plt.close(fig)


def threshold_figure(root: Path) -> None:
    table = pd.read_csv(root / "artifacts/tables/table_threshold_sensitivity_full.csv")
    adult = table[table["run"] == "adult_mi_x_seed"]
    pivot = adult.pivot(index="delta", columns="eta", values="flip_vs_world_frequency").sort_index(ascending=False)
    fig, ax = plt.subplots(figsize=(4.2, 3.5), dpi=180)
    im = ax.imshow(pivot.values, cmap="Blues")
    ax.set_xticks(range(len(pivot.columns)), [str(c) for c in pivot.columns])
    ax.set_yticks(range(len(pivot.index)), [str(c) for c in pivot.index])
    ax.set_xlabel("eta")
    ax.set_ylabel("delta")
    ax.set_title("Adult flips vs world-frequency")
    for i in range(pivot.shape[0]):
        for j in range(pivot.shape[1]):
            ax.text(j, i, int(pivot.values[i, j]), ha="center", va="center", fontsize=8)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    fig.savefig(root / "artifacts/figures/figure_4_threshold_sensitivity.png")
    plt.close(fig)


def case_trace_figure(root: Path) -> None:
    src = root / "artifacts/figures/figure_5_case_traces.png"
    if not src.exists():
        raise FileNotFoundError(src)
